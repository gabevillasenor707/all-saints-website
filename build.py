"""Build the All Saints site: wrap each page in src/pages with src/layout.html and write it to site/.

The English pages are written to site/. Each one is then also turned into its Spanish page by es.py
and written to site/espanol/ (the English home page becomes espanol/home.html).

Run from this folder:  python build.py
"""
import hashlib
import io
import os
import re
import shutil

import es
import study
import schema

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'src')
OUT = os.path.join(HERE, 'site')
SPANISH = 'espanol'  # the folder the Spanish side is published in

# Photographs of the building, stored with the site (credited in the footer). Replace the files in
# src/assets/photos with the church's own when they exist; keep the same names.
PHOTOS = {
    'PHOTO_EXTERIOR': 'assets/photos/exterior.jpg',
    'PHOTO_STREET': 'assets/photos/street.jpg',
    'PHOTO_SANCTUARY': 'assets/photos/sanctuary.jpg',
}
SITE = schema.SITE
REPLAY = '<button type="button" id="replay">Replay opening</button>'
NAV = ('visit', 'beliefs', 'about', 'contact', 'leadership', 'history', 'worship', 'bibleyear')
ABOUT_GROUP = ('about', 'beliefs', 'leadership', 'history', 'worship', 'bibleyear')
# Pages with no Spanish twin. Links to them sit between these two markers, and are left out of the Spanish side.
ENGLISH_ONLY = ('bible-in-a-year.html',)
ONLY_OPEN, ONLY_CLOSE = '<!-- english only -->', '<!-- /english only -->'


def read(path):
    with io.open(path, encoding='utf-8') as f:
        return f.read()


def write(path, text):
    with io.open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


def ticker(match, spanish=False):
    """The moving bar under a page's opening section, from a list of short phrases separated by |."""
    items = [i.strip() for i in match.group(1).split('|') if i.strip()]
    if spanish:
        items = [es.tr(i) for i in items]
    run = ' <i>&bull;</i> '.join(items) + ' <i>&bull;</i>'
    spoken = '. '.join(i.rstrip('.') for i in items) + '.'
    if spanish:
        spoken = es.OPEN + spoken + es.CLOSE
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


def addresses(name):
    """Where one page lives on the English side and on the Spanish side."""
    english = SITE + '/' + ('' if name == 'index.html' else name)
    spanish_name = 'home.html' if name == 'index.html' else name
    return english, SITE + '/' + SPANISH + '/' + spanish_name, spanish_name


def render(name, layout, stamp, spanish=False):
    """One finished page. Returns (page key, its address, the HTML)."""
    body = read(os.path.join(SRC, 'pages', name))
    meta = re.match(r'<!--\s*title:\s*(.*?)\s*\|\s*page:\s*(\w+)(?:\s*\|\s*description:\s*(.*?))?\s*-->\n', body)
    if not meta:
        raise SystemExit('%s: first line must be <!-- title: ... | page: ... [| description: ...] -->' % name)
    title, page, description = meta.group(1), meta.group(2), meta.group(3)
    english_url, spanish_url, _ = addresses(name)
    url = spanish_url if spanish else english_url
    if spanish:
        title, description = es.tr(title), es.tr(description)
    body = re.sub(r'[ \t]*<!--\s*ticker:\s*(.*?)\s*-->\n', lambda m: ticker(m, spanish), body)
    html = layout.replace('{{body}}', body[meta.end():].rstrip('\n'))
    if spanish:
        html = re.sub(r'[ \t]*' + re.escape(ONLY_OPEN) + '.*?' + re.escape(ONLY_CLOSE) + r'\n?', '', html, flags=re.S)
        # A link inside a sentence keeps its words and loses only the link.
        for target in ENGLISH_ONLY:
            html = re.sub(r'<a\b[^>]*href="%s"[^>]*>(.*?)</a>' % re.escape(target), r'\1', html, flags=re.S)
    html = html.replace(ONLY_OPEN, '').replace(ONLY_CLOSE, '')
    html = html.replace('{{title}}', title).replace('{{page}}', page)
    html = html.replace('{{build}}', stamp)
    html = html.replace('{{canonical}}', url)
    # Tell search engines that each page has a twin in the other language.
    twins = '' if page == 'notfound' or name in ENGLISH_ONLY else (
        '<link rel="alternate" hreflang="en" href="%s">\n<link rel="alternate" hreflang="es" href="%s">\n' % (english_url, spanish_url))
    html = html.replace('{{alternates}}', twins)
    html = html.replace('{{og-description}}', '<meta property="og:description" content="%s">\n' % description if description else '')
    html = html.replace('{{structured}}', schema.script(page, url, title, description, 'es' if spanish else 'en-US'))
    html = html.replace('{{description}}', '<meta name="description" content="%s">\n' % description if description else '')
    html = html.replace('{{group-about}}', ' data-current="true"' if page in ABOUT_GROUP else '')
    for key in NAV:
        html = html.replace('{{cur-%s}}' % key, ' aria-current="page"' if key == page else '')
    for key, path in PHOTOS.items():
        html = html.replace('{{%s}}' % key, path)
    left = re.findall(r'\{\{[\w-]+\}\}', html)
    if left:
        raise SystemExit('%s: unfilled placeholders %s' % (name, sorted(set(left))))
    if spanish:
        html = es.translate(html)
    elif page == 'notfound':
        # The not-found page is shown at whatever address was mistyped, in any folder, so its links start from the top.
        html = html.replace('<head>', '<head>' + chr(10) + '<base href="/">', 1)
    html = study.link_references(html, spanish)
    return page, url, html


def build():
    os.makedirs(os.path.join(OUT, SPANISH), exist_ok=True)
    layout = read(os.path.join(SRC, 'layout.html'))
    pages = sorted(n for n in os.listdir(os.path.join(SRC, 'pages')) if n.endswith('.html'))
    listed = []
    stamp = hashlib.sha1((read(os.path.join(SRC, 'styles.css')) + read(os.path.join(SRC, 'site.js'))).encode('utf-8')).hexdigest()[:8]
    for name in pages:
        page, url, html = render(name, layout, stamp)
        write(os.path.join(OUT, name), html)
        if page != 'notfound':
            listed.append(url)
    spanish_pages = [n for n in pages if n not in ENGLISH_ONLY]
    for name in spanish_pages:
        page, url, html = render(name, layout, stamp, spanish=True)
        write(os.path.join(OUT, SPANISH, addresses(name)[2]), html)
        if page != 'notfound':
            listed.append(url)
    # Someone who types the folder alone (/espanol/) is sent on to the Spanish home page.
    home = SITE + '/' + SPANISH + '/home.html'
    write(os.path.join(OUT, SPANISH, 'index.html'),
          '<!doctype html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n<title>All Saints Presbyterian</title>\n'
          '<link rel="canonical" href="%s">\n<meta http-equiv="refresh" content="0; url=home.html">\n</head>\n'
          '<body>\n<p><a href="home.html">All Saints Presbyterian en espa&ntilde;ol</a></p>\n</body>\n</html>\n' % home)
    for asset in ('styles.css', 'site.js', 'favicon.ico', 'favicon.svg', 'apple-touch-icon.png', 'icon-192.png', 'icon-512.png', 'site.webmanifest'):
        shutil.copyfile(os.path.join(SRC, asset), os.path.join(OUT, asset))
    shutil.copytree(os.path.join(SRC, 'assets'), os.path.join(OUT, 'assets'), dirs_exist_ok=True)
    # Files a public site needs: a list of pages for search engines, a welcome to crawlers, and the domain name.
    write(os.path.join(OUT, 'sitemap.xml'),
          '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + ''.join('  <url><loc>%s</loc></url>\n' % u for u in listed) + '</urlset>\n')
    write(os.path.join(OUT, 'robots.txt'), 'User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n' % SITE)
    write(os.path.join(OUT, 'CNAME'), 'oregonallsaintschurch.org\n')
    print('built %d pages in English and %d in Spanish into %s' % (len(pages), len(spanish_pages), OUT))
    if study.unlinked:
        print('\nScripture references left as plain text (book not listed in study.py): ' + ', '.join(sorted(set(study.unlinked))))
    if es.missing:
        # Not an error: the page is still built, with that sentence left in English until es.py has a line for it.
        print('\nSpanish wording missing for %d piece(s) of English (add them to STRINGS in es.py):' % len(set(es.missing)))
        for text in sorted(set(es.missing)):
            print('  - ' + text)


if __name__ == '__main__':
    build()
