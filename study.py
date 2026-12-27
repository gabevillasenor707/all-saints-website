"""Links from the All Saints site to Head in the Scripts (headinthescripts.com), the pastor's study site.

build.py hands each finished page to link_references() below. A Scripture reference that stands on its own
(in a <cite>, in a list item, or in a paragraph of references) becomes a link that opens that passage in
the study site's Bible reader. English pages open the English reader, Spanish pages the Spanish one.

The reader wants each book by its short code (Gen, 1Cor, Phil), so the names used on this site are listed
here beside their codes. A reference whose book is not listed is simply left as plain text.
"""
import re

SITE = 'https://headinthescripts.com'

_EN = ('Gen=Genesis|Exod=Exodus|Lev=Leviticus|Num=Numbers|Deut=Deuteronomy|Josh=Joshua|Judg=Judges|Ruth=Ruth|'
       '1Sam=1 Samuel|2Sam=2 Samuel|1Kgs=1 Kings|2Kgs=2 Kings|1Chr=1 Chronicles|2Chr=2 Chronicles|Ezra=Ezra|'
       'Neh=Nehemiah|Esth=Esther|Job=Job|Ps=Psalms|Ps=Psalm|Prov=Proverbs|Eccl=Ecclesiastes|Song=Song of Solomon|'
       'Isa=Isaiah|Jer=Jeremiah|Lam=Lamentations|Ezek=Ezekiel|Dan=Daniel|Hos=Hosea|Joel=Joel|Amos=Amos|'
       'Obad=Obadiah|Jonah=Jonah|Mic=Micah|Nah=Nahum|Hab=Habakkuk|Zeph=Zephaniah|Hag=Haggai|Zech=Zechariah|'
       'Mal=Malachi|Matt=Matthew|Mark=Mark|Luke=Luke|John=John|Acts=Acts|Rom=Romans|1Cor=1 Corinthians|'
       '2Cor=2 Corinthians|Gal=Galatians|Eph=Ephesians|Phil=Philippians|Col=Colossians|1Thess=1 Thessalonians|'
       '2Thess=2 Thessalonians|1Tim=1 Timothy|2Tim=2 Timothy|Titus=Titus|Phlm=Philemon|Heb=Hebrews|Jas=James|'
       '1Pet=1 Peter|2Pet=2 Peter|1John=1 John|2John=2 John|3John=3 John|Jude=Jude|Rev=Revelation')
_ES = ('Gen=Génesis|Exod=Éxodo|Lev=Levítico|Num=Números|Deut=Deuteronomio|Josh=Josué|Judg=Jueces|Ruth=Rut|'
       '1Sam=1 Samuel|2Sam=2 Samuel|1Kgs=1 Reyes|2Kgs=2 Reyes|1Chr=1 Crónicas|2Chr=2 Crónicas|Ezra=Esdras|'
       'Neh=Nehemías|Esth=Ester|Job=Job|Ps=Salmos|Ps=Salmo|Prov=Proverbios|Eccl=Eclesiastés|Song=Cantares|'
       'Isa=Isaías|Jer=Jeremías|Lam=Lamentaciones|Ezek=Ezequiel|Dan=Daniel|Hos=Oseas|Joel=Joel|Amos=Amós|'
       'Obad=Abdías|Jonah=Jonás|Mic=Miqueas|Nah=Nahúm|Hab=Habacuc|Zeph=Sofonías|Hag=Hageo|Zech=Zacarías|'
       'Mal=Malaquías|Matt=Mateo|Mark=Marcos|Luke=Lucas|John=Juan|Acts=Hechos|Rom=Romanos|1Cor=1 Corintios|'
       '2Cor=2 Corintios|Gal=Gálatas|Eph=Efesios|Phil=Filipenses|Col=Colosenses|1Thess=1 Tesalonicenses|'
       '2Thess=2 Tesalonicenses|1Tim=1 Timoteo|2Tim=2 Timoteo|Titus=Tito|Phlm=Filemón|Heb=Hebreos|Jas=Santiago|'
       '1Pet=1 Pedro|2Pet=2 Pedro|1John=1 Juan|2John=2 Juan|3John=3 Juan|Jude=Judas|Rev=Apocalipsis')


def _codes(listing):
    return {name: code for code, name in (pair.split('=') for pair in listing.split('|'))}


BOOKS = {False: _codes(_EN), True: _codes(_ES)}
LABEL = {False: 'Open %s in the Head in the Scripts Bible reader', True: 'Abrir %s en el lector bíblico de Head in the Scripts'}

# A reference standing alone inside one of these: book, chapter, first verse, then whatever follows
# (a verse range, or further references after a semicolon), up to the closing tag.
_ALONE = re.compile(
    r'(<cite>|<li>|<p class="refs">)'
    r'((?:[1-3] )?[A-Za-zÁÉÍÓÚÑáéíóúñ]+(?: of Solomon)?) (\d+):(\d+)([^<]*)'
    r'(</cite>|</li>|</p>)')

unlinked = []  # references met while building whose book name is not in the lists above


def link_references(html, spanish=False):
    """The page with each stand-alone Scripture reference turned into a link to that passage."""
    books = BOOKS[spanish]
    reader = SITE + ('/es/study' if spanish else '/study')

    def link(m):
        opening, book, chapter, verse, rest, closing = m.groups()
        code = books.get(book)
        if code is None:
            unlinked.append('%s %s:%s' % (book, chapter, verse))
            return m.group(0)
        text = '%s %s:%s%s' % (book, chapter, verse, rest)
        return '%s<a class="ref-link" href="%s?book=%s&amp;chapter=%s&amp;verse=%s" target="_blank" rel="noopener" title="%s">%s</a>%s' % (
            opening, reader, code, chapter, verse, LABEL[spanish] % text, text, closing)

    html = _ALONE.sub(link, html)
    if spanish:
        # The study site has Spanish versions of these pages; the ordination prep page is English only.
        for path in ('/learn-biblical-greek', '/learn-biblical-hebrew', '/class-notes', '/study', '/'):
            html = html.replace('href="%s%s"' % (SITE, path), 'href="%s/es%s"' % (SITE, path.rstrip('/')))
    return html
