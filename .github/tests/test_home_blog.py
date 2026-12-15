"""Exercise both the publication hook and the build, always in a temporary site."""
import re
import unittest
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch

import auto_blog
from sync_home_blog import BLOG, START, END, sync_home_blog

ROOT = Path(__file__).resolve().parents[2]


class HomeBlogTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.home = self.root / 'index.html'
        self.home.write_bytes((ROOT / 'index.html').read_bytes())
        self.blog = self.root / BLOG / 'index.html'
        self.blog.parent.mkdir()
        self.blog.write_text('<div class="blog-grid">\n</div>', encoding='utf-8')
        (self.root / 'truck.jpg').touch()
        self.add_card('first', '2024-01-02')
        self.add_card('second', '2024-01-02')
        self.add_card('third', '1 января 2024', legacy=True)

    def make_page(self, slug):
        page = self.blog.parent / 'post' / slug / 'index.html'
        page.parent.mkdir(parents=True)
        page.write_text(f'<h1>{slug}</h1>', encoding='utf-8')
        return page

    def add_card(self, slug, published, attrs='', legacy=False):
        page = self.make_page(slug)
        tag = 'h3' if legacy else 'h2'
        card = f"""<article class="blog-card" {attrs}>
          <a href="/{BLOG}/post/{slug}/">
            <div class="blog-card-img" style="background-image:url('/truck.jpg')"></div>
            <div class="blog-card-date">{published}</div>
            <{tag} class="blog-card-title multimodal-title">{slug}</{tag}>
            <p>Пример &amp; описание</p>
          </a>
        </article>"""
        source = self.blog.read_text(encoding='utf-8')
        self.blog.write_text(source.removesuffix('</div>') + card + '</div>', encoding='utf-8')
        return page

    def slugs(self):
        source = self.home.read_text(encoding='utf-8').split(START)[1].split(END)[0]
        return re.findall(r'href="/poleznaya-informaciya/post/([\w-]+)/"', source)

    def test_publication_updates_home_without_editing_it(self):
        sync_home_blog(self.root)
        self.assertEqual(self.slugs(), ['first', 'second', 'third'])
        (self.root / 'sitemap.xml').write_text('<urlset></urlset>', encoding='utf-8')
        # Exercise the actual queue entry point. No AI or Git calls leave this fixture.
        push = Mock(side_effect=lambda _: self.assertEqual(self.slugs(), ['synthetic', 'first', 'second']))
        with patch('builtins.print'), patch.multiple(
            auto_blog, BASE=self.root, TODAY='2024-01-03',
            make_slug=Mock(return_value='synthetic'),
            generate_content=Mock(return_value='<p>Пример</p>'),
            git_push=push,
        ):
            auto_blog.create_post('Тест &amp; пример', 'Новая статья', 'пример', image='truck.jpg')
        push.assert_called_once()
        self.assertEqual(self.slugs(), ['synthetic', 'first', 'second'])
        result = self.home.read_text(encoding='utf-8')
        self.assertIn('<h3>Тест &amp; пример</h3>', result)
        self.assertIn('<p>Новая статья</p>', result)
        self.assertIn('3 января 2024', result)

    def test_build_uses_publication_date_not_position_or_file_time(self):
        self.add_card('later', '2024-01-04')
        self.add_card('backdated', '2023-12-31')
        self.add_card('draft', '2024-01-06', 'data-status="draft"')
        self.add_card('hidden', '2024-01-06', 'hidden')
        self.add_card('scheduled', '2024-01-07')
        self.make_page('unlisted')
        sync_home_blog(self.root, today=date(2024, 1, 6))
        self.assertEqual(self.slugs(), ['later', 'first', 'second'])
        sync_home_blog(self.root, today=date(2024, 1, 7))
        self.assertEqual(self.slugs(), ['scheduled', 'later', 'first'])

    def test_only_generated_region_changes_and_rebuild_is_stable(self):
        before = self.home.read_bytes()
        blog = self.blog.read_bytes()
        sync_home_blog(self.root)
        after = self.home.read_bytes()
        self.assertEqual(before.partition(START.encode())[0], after.partition(START.encode())[0])
        self.assertEqual(before.partition(END.encode())[2], after.partition(END.encode())[2])
        self.assertIn('1 января 2024'.encode(), after)
        self.assertIn(b'src="/truck.jpg"', after)
        sync_home_blog(self.root)
        self.assertEqual(after, self.home.read_bytes())
        self.assertEqual(blog, self.blog.read_bytes())

    def test_broken_top_link_or_image_stops_build_before_replacing_home(self):
        before = self.home.read_bytes()
        page = self.add_card('broken', '2024-02-01')
        page.unlink()
        with self.assertRaisesRegex(ValueError, 'Missing article'):
            sync_home_blog(self.root)
        page.touch()
        (self.root / 'truck.jpg').unlink()
        with self.assertRaisesRegex(ValueError, 'cover'):
            sync_home_blog(self.root)
        self.assertEqual(before, self.home.read_bytes())

    def test_missing_markers_stop_build(self):
        original = self.home.read_bytes().replace(START.encode(), b'')
        self.home.write_bytes(original)
        with self.assertRaisesRegex(ValueError, 'markers'):
            sync_home_blog(self.root)
        self.assertEqual(original, self.home.read_bytes())
