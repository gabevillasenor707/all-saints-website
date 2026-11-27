"""Build the All Saints site: wrap each page in src/pages with src/layout.html and write it to site/.

Run from this folder:  python build.py
"""
import hashlib
import io
import os
import re
import shutil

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
SITE = 'https://oregonallsaintschurch.org'
# Facts search engines can read. Only details the church has confirmed.
STRUCTURED = '''<script type="application/ld+json">
{"@context": "https://schema.org", "@type": "Church", "@id": "https://oregonallsaintschurch.org/#church",
 "name": "All Saints Presbyterian", "url": "https://oregonallsaintschurch.org/",
 "address": {"@type": "PostalAddress", "streetAddress": "405 E California St", "addressLocality": "Jacksonville", "addressRegion": "OR", "postalCode": "97530", "addressCountry": "US"}}
</script>
'''
REPLAY = '<button type="button" id="replay">Replay opening</button>'
NAV = ('visit', 'beliefs', 'about', 'contact', 'leadership', 'history', 'worship')
ABOUT_GROUP = ('about', 'beliefs', 'leadership', 'history', 'worship')


def read(path):
    with io.open(path, encoding='utf-8') as f:
        return f.read()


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
        html = layout.replace('{{body}}', body[meta.end():].rstrip('\n'))
        html = html.replace('{{title}}', title).replace('{{page}}', page)
        html = html.replace('{{build}}', stamp)
        path = '' if name == 'index.html' else name
        html = html.replace('{{canonical}}', SITE + '/' + path)
        html = html.replace('{{og-description}}', '<meta property="og:description" content="%s">\n' % description if description else '')
        html = html.replace('{{structured}}', STRUCTURED if page == 'home' else '')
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
