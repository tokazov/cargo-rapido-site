"""Regression checks for the tracked sitemap and car transporter JSON-LD."""
import json
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import build

ROOT = Path(__file__).resolve().parents[2]
ORIGIN = 'https://cargorapido.com/'


def unique_fields(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError('Repeated JSON-LD property')
    return obj


class PageHead(HTMLParser):
    def __init__(self):
        super().__init__()
        self.canonical = []
        self.blocked = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'link' and a.get('rel') == 'canonical':
            self.canonical.append(a.get('href'))
        if tag == 'meta' and a.get('name', '').lower() in ('robots', 'googlebot'):
            if re.search(r'\b(noindex|none)\b', a.get('content', ''), re.I):
                self.blocked = True


class SitemapTest(unittest.TestCase):
    def test_public_pages_and_articles(self):
        urls = build.validate_sitemap(ROOT)
        expected = set()
        for pattern in ('index.html', '*/index.html', 'poleznaya-informaciya/post/*/index.html'):
            for page in ROOT.glob(pattern):
                if page.parent.name.startswith('.') or page.parent.name == 'dashboard':
                    continue
                url = ORIGIN + page.relative_to(ROOT).as_posix().removesuffix('index.html')
                head = PageHead()
                head.feed(page.read_text(encoding='utf-8').split('</head>', 1)[0])
                if not head.blocked and head.canonical == [url]:
                    expected.add(url)
        self.assertEqual(expected, urls)

    def test_legacy_build_keeps_map_intact(self):
        with TemporaryDirectory() as directory:
            out = Path(directory) / 'sitemap.xml'
            data = (ROOT / 'sitemap.xml').read_bytes()
            out.write_bytes(data)
            for url in build.validate_sitemap(ROOT):
                page = Path(directory) / url[len(ORIGIN):] / 'index.html'
                page.parent.mkdir(parents=True, exist_ok=True)
                page.touch()
            with patch.object(build, 'BASE', directory), patch.object(build, 'git_commit'):
                build.block1_sitemap_robots()
            self.assertEqual(data, out.read_bytes())

    def test_car_service_has_one_description(self):
        page = ROOT / 'perevozka-avtomobilya-na-avtovoze/index.html'
        blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>',
                            page.read_text(encoding='utf-8'), re.S)
        data = [json.loads(block, object_pairs_hook=unique_fields) for block in blocks]
        services = [block for block in data if block.get('@type') == 'Service']
        self.assertEqual(len(services), 1)
        self.assertTrue(services[0]['description'])
