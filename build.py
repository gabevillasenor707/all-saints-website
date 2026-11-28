"""Build the All Saints site: wrap each page in src/pages with src/layout.html and write it to site/.

Run from this folder:  python build.py
"""
import hashlib
import io
import os
import re
import shutil

import schema

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'src')
OUT = os.path.join(HERE, 'site')

# Photographs of the building, stored with the site (credited in the footer). Replace the files in
# src/assets/photos with the church's own when they exist; keep the same names.
PHOTOS = {
    'PHOTO_EXTERIOR': 'assets/photos/exterior.jpg',
    'PHOTO_STREET': 'assets/photos/street.jpg',
    'PHOTO_SANCTUARY': 'assets/photos/sanctuary.jpg',
}
SITE = schema.SITE
REPLAY = '<button type="button" id="replay">Replay opening</button>'
NAV = ('visit', 'beliefs', 'about', 'contact', 'leadership', 'history', 'worship')
ABOUT_GROUP = ('about', 'beliefs', 'leadership', 'history', 'worship')


def read(path):
    with io.open(path, encoding='utf-8') as f:
        return f.read()


def ticker(match):
    """The moving bar under a page's opening section, from a list of short phrases separated by |."""
    items = [i.strip() for i in match.group(1).split('|') if i.strip()]
    run = ' <i>&bull;</i> '.join(items) + ' <i>&bull;</i>'
    spoken = '. '.join(i.rstrip('.') for i in items) + '.'
    lines = [
        '  <div class="ticker caps">',
        '    <p class="visually-hidden">%s</p>' % spoken,
        '    <div class="ticker-view">',
        '      <div class="ticker-track" aria-hidden="true">',
        '        <span>%s</span>' % run,
        '        <span>%s</span>' % run,
        '      </div>',
        '    </div>',
        '    <button type="button" class="ticker-toggle" id="ticker-toggle" aria-pressed="false" aria-label="Pause the moving text">',
        '      <svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path class="i-pause" d="M4 3h3v10H4zM9 3h3v10H9z"/><path class="i-play" d="M5 3l8 5-8 5z"/></svg>',
        '    </button>',
        '  </div>',
    ]
    return chr(10).join(lines) + chr(10)


def build():
    os.makedirs(OUT, exist_ok=True)
    layout = read(os.path.join(SRC, 'layout.html'))
    pages = sorted(n for n in os.listdir(os.path.join(SRC, 'pages')) if n.endswith('.html'))
    listed = []
    stamp = hashlib.sha1((read(os.path.join(SRC, 'styles.css')) + read(os.path.join(SRC, 'site.js'))).encode('utf-8')).hexdigest()[:8]
    for name in pages:
        body = read(os.path.join(SRC, 'pages', name))
        meta = re.match(r'<!--\s*title:\s*(.*?)\s*\|\s*page:\s*(\w+)(?:\s*\|\s*description:\s*(.*?))?\s*-->\n', body)
        if not meta:
            raise SystemExit('%s: first line must be <!-- title: ... | page: ... [| description: ...] -->' % name)
        title, page, description = meta.group(1), meta.group(2), meta.group(3)
        body = re.sub(r'[ \t]*<!--\s*ticker:\s*(.*?)\s*-->\n', ticker, body)
        html = layout.replace('{{body}}', body[meta.end():].rstrip('\n'))
        html = html.replace('{{title}}', title).replace('{{page}}', page)
        html = html.replace('{{build}}', stamp)
        path = '' if name == 'index.html' else name
        html = html.replace('{{canonical}}', SITE + '/' + path)
        html = html.replace('{{og-description}}', '<meta property="og:description" content="%s">\n' % description if description else '')
        html = html.replace('{{structured}}', schema.script(page, SITE + '/' + path, title, description))
        if page != 'notfound':
            listed.append(SITE + '/' + path)
        html = html.replace('{{description}}', '<meta name="description" content="%s">\n' % description if description else '')
        html = html.replace('{{group-about}}', ' data-current="true"' if page in ABOUT_GROUP else '')
        for key in NAV:
            html = html.replace('{{cur-%s}}' % key, ' aria-current="page"' if key == page else '')
        for key, url in PHOTOS.items():
            html = html.replace('{{%s}}' % key, url)
        left = re.findall(r'\{\{[\w-]+\}\}', html)
        if left:
            raise SystemExit('%s: unfilled placeholders %s' % (name, sorted(set(left))))
        with io.open(os.path.join(OUT, name), 'w', encoding='utf-8', newline='\n') as f:
            f.write(html)
    for asset in ('styles.css', 'site.js', 'favicon.ico', 'favicon.svg', 'apple-touch-icon.png', 'icon-192.png', 'icon-512.png', 'site.webmanifest'):
        shutil.copyfile(os.path.join(SRC, asset), os.path.join(OUT, asset))
    shutil.copytree(os.path.join(SRC, 'assets'), os.path.join(OUT, 'assets'), dirs_exist_ok=True)
    # Files a public site needs: a list of pages for search engines, a welcome to crawlers, and the domain name.
    with io.open(os.path.join(OUT, 'sitemap.xml'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        f.write(''.join('  <url><loc>%s</loc></url>\n' % u for u in listed))
        f.write('</urlset>\n')
    with io.open(os.path.join(OUT, 'robots.txt'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n' % SITE)
    with io.open(os.path.join(OUT, 'CNAME'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('oregonallsaintschurch.org\n')
    print('built %d pages into %s' % (len(pages), OUT))


if __name__ == '__main__':
    build()
