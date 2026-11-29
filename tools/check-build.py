"""Verify local output only; never contacts the live service."""
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

root = Path(__file__).resolve().parents[1]
out = root / 'dist'
spec = json.loads((root / 'content/catalog.json').read_text(encoding='utf-8'))

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
        self.tutorials = 0
    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if 'id' in data:
            self.ids.add(data['id'])
        assert tag not in {'form', 'iframe', 'video'}, 'No forms, embeds or hosted media in this edition'
        if tag == 'script':
            assert data.get('src','').startswith('/assets/'), 'Scripts must be self-hosted'
        for kind in ('href', 'src'):
            if value := data.get(kind):
                self.links.append(value)
        self.tutorials += int('data-entry' in data)

def local_file(url):
    dest = out / url.path.lstrip('/')
    return dest / 'index.html' if dest.is_dir() else dest

pages = {}
for file in sorted(out.rglob('*.html')):
    page = Page()
    page.feed(file.read_text(encoding='utf-8'))
    pages[file] = page
for file, page in pages.items():
    for url in map(urlsplit,page.links):
        if url.scheme or url.netloc:
            assert url.scheme == 'https' and url.netloc in {'airesourcepro.com', 'projectatom.ai'}, url
            continue
        dest = local_file(url) if url.path else file
        assert dest.is_file(), f'{file.name} links to missing {url.geturl()}'
        if url.fragment and dest in pages:
            assert url.fragment in pages[dest].ids, f'{file.name} links to missing anchor {url.geturl()}'

catalog = pages[out / 'tutorials/index.html']
videos = pages[out / 'videos/index.html']
assert len(pages) == len(spec['tracks']) + 5
assert catalog.tutorials == len(spec['tutorials'])
assert videos.tutorials == sum(v['format'] == 'Video + article' for v in spec['tutorials'])
for track in spec['tracks']:
    slug = track['slug']
    assert pages[out / slug / 'index.html'].tutorials == sum(x['track'] == slug for x in spec['tutorials'])
assert not (out/'api').exists() and not (out/'login').exists() and not (out/'account').exists()
print(f'Checked {len(pages)} static pages and internal links, {catalog.tutorials} tutorial entries and {videos.tutorials} video listings. No forms, embeds, analytics or private routes.')
