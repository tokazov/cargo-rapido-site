"""Build the static homepage preview from the published blog, without network I/O."""
import re
from datetime import date, datetime, timedelta, timezone
from html import escape
from html.parser import HTMLParser
from pathlib import Path

BLOG = 'poleznaya-informaciya'
MONTHS = ('января', 'февраля', 'марта', 'апреля', 'мая', 'июня',
          'июля', 'августа', 'сентября', 'октября', 'ноября', 'декабря')
START = '<!-- latest-posts:start -->'
END = '<!-- latest-posts:end -->'


def publication_date(value):
    if ' ' not in value:
        return date.fromisoformat(value)
    # The first seven posts predate the ISO format.
    day, month, year = value.split()
    return date(int(year), MONTHS.index(month.lower()) + 1, int(day))


class BlogCards(HTMLParser):
    """Only listed article.blog-card entries are public. Never scan post folders."""

    def __init__(self):
        super().__init__()
        self.cards = []
        self.card = self.field = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = attrs.get('class', '').split()
        if tag == 'article' and 'blog-card' in classes:
            public = ('hidden' not in attrs and 'draft' not in classes
                      and attrs.get('data-status', 'published') == 'published'
                      and attrs.get('data-draft', 'false') != 'true'
                      and attrs.get('data-published', 'true') != 'false')
            self.card = {} if public else None
        if self.card is None:
            return
        if tag == 'a' and 'href' in attrs:
            self.card.setdefault('href', attrs['href'])
        elif 'blog-card-img' in classes:
            cover = re.search(r"""url\(\s*['"]?(/[\w./-]+)['"]?\s*\)""", attrs.get('style', ''))
            if cover:
                self.card['image'] = cover[1]
        elif 'blog-card-date' in classes:
            self.field = 'date'
        elif tag in ('h2', 'h3'):
            self.field = 'title'
        elif tag == 'p':
            self.field = 'description'

    def handle_data(self, data):
        if self.card is not None and self.field:
            self.card[self.field] = self.card.get(self.field, '') + data

    def handle_endtag(self, tag):
        if tag == 'article' and self.card is not None:
            self.cards.append({k: v.strip() for k, v in self.card.items()})
            self.card = None
        if tag in ('div', 'h2', 'h3', 'p', 'article'):
            self.field = None


def latest_cards(root, today):
    catalog = BlogCards()
    catalog.feed((root / BLOG / 'index.html').read_text(encoding='utf-8'))
    catalog.close()
    posts = []
    for card in catalog.cards:
        published = publication_date(card['date'])
        if published <= today:
            posts.append((published, card))
    # Python's stable sort preserves the blog's editorial order within a day.
    posts.sort(key=lambda item: item[0], reverse=True)
    latest = posts[:3]
    if len({card['href'] for _, card in latest}) != 3:
        raise ValueError('Expected three distinct published articles')
    for _, card in latest:
        if not re.fullmatch(rf'/{BLOG}/post/[\w-]+/', card['href']):
            raise ValueError('Invalid blog URL')
        if not (root / card['href'][1:] / 'index.html').is_file():
            raise ValueError('Missing article: ' + card['href'])
        if not card.get('title') or not card.get('description'):
            raise ValueError('Incomplete blog card: ' + card['href'])
        image = card.get('image', '')
        if not re.fullmatch(r'/(?:[\w-]+/)*[\w.-]+\.(?:jpe?g|png|webp|avif)', image, re.I) or not (root / image[1:]).is_file():
            raise ValueError('Missing or invalid blog cover: ' + image)
    return latest


def render_card(published, card):
    label = f'{published.day} {MONTHS[published.month - 1]} {published.year}'
    return f'''    <a href="{escape(card['href'])}" class="blog-card" style="display:flex;flex-direction:column">
      <img src="{escape(card['image'])}" alt="" loading="lazy" style="width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:10px;margin-bottom:18px">
      <div class="blog-date">{label}</div>
      <h3>{escape(card['title'])}</h3>
      <p>{escape(card['description'])}</p>
      <div class="blog-read" style="margin-top:auto">Читать <i class="fas fa-arrow-right"></i></div>
    </a>'''


def sync_home_blog(root, today=None):
    today = today or datetime.now(timezone(timedelta(hours=4))).date()  # Tbilisi
    home = root / 'index.html'
    source = home.read_bytes().decode('utf-8')
    if source.count(START) != 1 or source.count(END) != 1 or source.index(START) >= source.index(END):
        raise ValueError('Missing or ambiguous homepage blog markers')
    newline = '\r\n' if '\r\n' in source else '\n'
    cards = [render_card(day, card) for day, card in latest_cards(root, today)]
    block = '\n'.join(cards).replace('\n', newline)
    result = source.split(START)[0] + START + newline + block + newline + '    ' + END + source.split(END)[1]
    if result != source:
        home.write_bytes(result.encode('utf-8'))


if __name__ == '__main__':
    sync_home_blog(Path(__file__).resolve().parent)
