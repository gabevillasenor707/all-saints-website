"""Structured data (JSON-LD) for each page of the All Saints site.

Every fact here is shown on the page that carries it and has been confirmed by the church.
Nothing is included that the church has not stated: no ratings, no opening hours, no denomination
membership (the church is still working on becoming a PCA mission church), no map coordinates.

The church (a group of people) and the building it meets in are separate things:
  - #organization : All Saints Presbyterian
  - #place        : the Historic Presbyterian Church, where it gathers
"""
import html
import json

SITE = 'https://oregonallsaintschurch.org'
ORG = SITE + '/#organization'
PLACE = SITE + '/#place'
WEBSITE = SITE + '/#website'
EVENT = SITE + '/#first-service'
PERSON = SITE + '/leadership.html#gabriel-villasenor'

ADDRESS = {
    '@type': 'PostalAddress',
    'streetAddress': '405 E California St',
    'addressLocality': 'Jacksonville',
    'addressRegion': 'OR',
    'postalCode': '97530',
    'addressCountry': 'US',
}

ORGANIZATION = {
    '@type': 'Organization',
    '@id': ORG,
    'name': 'All Saints Presbyterian',
    'url': SITE + '/',
    'description': 'All Saints Presbyterian is a Reformed church gathered around the ordinary means of grace: Word, sacraments, and prayer.',
    'logo': {'@type': 'ImageObject', 'url': SITE + '/icon-512.png', 'width': 512, 'height': 512},
    'address': ADDRESS,
    'location': {'@id': PLACE},
    'email': 'gabriel@oregonallsaintschurch.org',
    'telephone': '+1-541-630-3974',
    'sameAs': [
        'https://www.facebook.com/oregonallsaintschurch',
        'https://www.instagram.com/oregonallsaintschurch/',
    ],
}

BUILDING = {
    '@type': 'Church',
    '@id': PLACE,
    'name': 'Historic Presbyterian Church',
    'address': ADDRESS,
    'image': SITE + '/assets/photos/exterior.jpg',
}

SITE_NODE = {
    '@type': 'WebSite',
    '@id': WEBSITE,
    'url': SITE + '/',
    'name': 'All Saints Presbyterian',
    'inLanguage': 'en-US',
    'publisher': {'@id': ORG},
}

FIRST_SERVICE = {
    '@type': 'Event',
    '@id': EVENT,
    'name': 'First service of All Saints Presbyterian',
    'startDate': '2027-01-24T09:00:00-08:00',
    'description': 'Servicio en español at 9:00 a.m. English service at 10:45 a.m.',
    'eventStatus': 'https://schema.org/EventScheduled',
    'eventAttendanceMode': 'https://schema.org/OfflineEventAttendanceMode',
    'location': {'@id': PLACE},
    'organizer': {'@id': ORG},
}

CHURCH_PLANTER = {
    '@type': 'Person',
    '@id': PERSON,
    'name': 'Gabriel Villaseñor',
    'jobTitle': 'Church Planter',
    'worksFor': {'@id': ORG},
    'image': SITE + '/assets/pastor-gabriel-villasenor.jpg',
    'email': 'gabriel@oregonallsaintschurch.org',
}

# What kind of page each one is, what it is mainly about, and anything extra it describes.
PAGES = {
    'home':       {'type': 'WebPage',     'main': ORG,    'extra': [FIRST_SERVICE]},
    'visit':      {'type': 'WebPage',     'main': PLACE,  'extra': [FIRST_SERVICE]},
    'newhere':    {'type': 'WebPage',     'main': None,   'extra': []},
    'children':   {'type': 'WebPage',     'main': None,   'extra': []},
    'table':      {'type': 'WebPage',     'main': None,   'extra': []},
    'bring':      {'type': 'WebPage',     'main': None,   'extra': []},
    'worship':    {'type': 'WebPage',     'main': None,   'extra': []},
    'about':      {'type': 'AboutPage',   'main': ORG,    'extra': []},
    'beliefs':    {'type': 'WebPage',     'main': None,   'extra': []},
    'leadership': {'type': 'WebPage',     'main': PERSON, 'extra': [CHURCH_PLANTER]},
    'history':    {'type': 'WebPage',     'main': PLACE,  'extra': []},
    'bibleyear':  {'type': 'CollectionPage', 'main': None, 'extra': []},
    'contact':    {'type': 'ContactPage', 'main': ORG,    'extra': []},
}


def graph(page, url, title, description, language='en-US'):
    """The linked data for one page, or None for pages that should carry none (the not-found page)."""
    spec = PAGES.get(page)
    if spec is None:
        return None
    node = {
        '@type': spec['type'],
        '@id': url + '#webpage',
        'url': url,
        'name': html.unescape(title),
        'inLanguage': language,
        'isPartOf': {'@id': WEBSITE},
        'about': {'@id': ORG},
    }
    if description:
        node['description'] = html.unescape(description)
    if spec['main']:
        node['mainEntity'] = {'@id': spec['main']}
    return {'@context': 'https://schema.org', '@graph': [SITE_NODE, ORGANIZATION, BUILDING, node] + spec['extra']}


def script(page, url, title, description, language='en-US'):
    """The same data as an HTML script element, safe to place in a page."""
    data = graph(page, url, title, description, language)
    if data is None:
        return ''
    text = json.dumps(data, ensure_ascii=False, indent=1).replace('<', '\\u003c')
    return '<script type="application/ld+json">\n' + text + '\n</script>\n'
