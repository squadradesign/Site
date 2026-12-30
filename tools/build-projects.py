#!/usr/bin/env python3
"""Builds the project (case) pages from content/projects/*.json.

    EN: projects/<slug>.html      PT: pt/projects/<slug>.html

Navigation, CTA and footer are copied from studio.html / pt/studio.html,
so run tools/build-pt.py first (it calls this script at the end).

Images go in assets/projects/ with the file names used in the JSON
(e.g. pinea-01-cover.jpg). A .webp with the same name is used when present.
While an image file does not exist, a blue-grey box with the right
proportion is shown instead.
"""
import glob, html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOMAIN = 'https://squadradsgn.com.br'

L = {
 'en': {'client': 'Client', 'services': 'Services', 'overview': 'Project overview',
        'gallery_pill': 'Project gallery', 'gallery': 'Selected moments from the work.', 'next': 'Next project',
        'continue': 'Continue exploring the work', 'back': 'Back to all projects',
        'view': 'View project'},
 'pt': {'client': 'Cliente', 'services': 'Serviços', 'overview': 'Visão geral',
        'gallery_pill': 'Galeria do projeto', 'gallery': 'Momentos selecionados do projeto.', 'next': 'Próximo projeto',
        'continue': 'Continue explorando os projetos', 'back': 'Voltar para todos os projetos',
        'view': 'Ver projeto'},
}
DOTS = '<span class="d"><i></i><i></i><i></i></span>'
RATIO = {'image-full': 'r169', 'image-portrait': 'r45', 'image-pair': 'r11', 'image-side': 'r54'}


RATIOS = {'16:9': 'r169', '1:1': 'r11', '4:5': 'r45', '4:3': 'r43', '5:4': 'r54'}


def ratio_of(block, item):
    # optional "ratio" on the item or the block (e.g. "4:3") overrides the type's default
    r = item.get('ratio') or block.get('ratio')
    if r and r not in RATIOS:  # any other "W:H" keeps the photo's own proportion
        return 'rx" style="aspect-ratio:%s/%s' % tuple(r.split(':'))
    return RATIOS[r] if r else RATIO[block['type']]


def fit_cols(block):
    # "layout": "fit" on an image-pair: each column as wide as its image's proportion, so both share one height
    fr = []
    for i in block['items']:
        w, h = (i.get('ratio') or block.get('ratio')).split(':')
        fr.append('minmax(0,%.4ffr)' % (float(w) / float(h)))
    return ' style="--cols:%s"' % ' '.join(fr)


def e(s):
    return html.escape(s, quote=True)


def picture(file, alt, ratio, up):
    """Image if the file exists in assets/projects/, else a placeholder box."""
    path = os.path.join(ROOT, 'assets', 'projects', file)
    if not os.path.exists(path):
        return '<div class="cph %s" role="img" aria-label="%s"></div>' % (ratio, e(alt))
    src = up + 'assets/projects/' + file
    webp = os.path.splitext(path)[0] + '.webp'
    img = '<img class="case-img %s" src="%s" alt="%s" loading="lazy">' % (ratio, src, e(alt))
    if os.path.exists(webp):
        return '<picture><source srcset="%s" type="image/webp">%s</picture>' % (os.path.splitext(src)[0] + '.webp', img)
    return img


def shell(lang):
    src = os.path.join(ROOT, 'studio.html' if lang == 'en' else 'pt/studio.html')
    s = open(src, encoding='utf-8').read()
    head = s[:s.index('<section class="page-hero')]
    rib = s.index('<div class="ribbon"')
    cta = s.rindex('<section>', 0, rib)
    tail = s[cta:]   # CTA, word ribbon (same as the other pages) and footer
    star = re.search(r'<b><svg.*?</svg></b>', s[rib:], re.S).group(0)
    return head, tail, star


def prefix(s):
    # pages live one folder deeper: every relative link gets ../
    return re.sub(r'(href|src|srcset)="(?!https?:|mailto:|tel:|#|/|data:)', r'\1="../', s)


def card(p, lang, i, up_assets):
    t = L[lang]
    cov = p['cover']
    path = os.path.join(ROOT, 'assets', 'projects', cov['file'])
    img = picture(cov['file'], cov['alt'][lang], '', up_assets).replace('class="case-img "', 'class="case-img"') if os.path.exists(path) else ''
    return ('<article class="proj"><div class="proj-img v%d">%s<span class="pill white proj-tag">%s</span></div>'
            '<h3>%s</h3><a class="btn sm out white proj-btn" href="%s.html">%s%s</a></article>'
            % (i % 3, img, e(p['tag'][lang]), e(p['title'][lang]), p['slug'], t['view'], DOTS))


def page(p, allp, lang):
    t = L[lang]
    head, tail, star = shell(lang)
    up = '../' if lang == 'en' else '../../'   # from the page to the site root
    title = p['title'][lang]
    desc = p['summary'][lang]
    en_url = '%s/projects/%s.html' % (DOMAIN, p['slug'])
    pt_url = '%s/pt/projects/%s.html' % (DOMAIN, p['slug'])

    head = prefix(head)
    head = re.sub(r'<title>.*?</title>', '<title>%s — Squadra</title>' % e(title), head)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % e(desc), head)
    head = re.sub(r'<link rel="alternate" hreflang="en" href="[^"]*">', '<link rel="alternate" hreflang="en" href="%s">' % en_url, head)
    head = re.sub(r'<link rel="alternate" hreflang="pt-BR" href="[^"]*">', '<link rel="alternate" hreflang="pt-BR" href="%s">' % pt_url, head)
    head = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % (en_url if lang == 'en' else pt_url), head)
    head = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s — Squadra">' % e(title), head)
    head = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % e(desc), head)
    head = head.replace(' class=on>', '>').replace('work.html">', 'work.html" class=on>', 1)
    if lang == 'en':
        sw = '<a href="%s.html" class="on" aria-current="true">EN</a><span>/</span><a href="../pt/projects/%s.html" hreflang="pt-BR">PT</a>' % (p['slug'], p['slug'])
    else:
        sw = '<a href="../../projects/%s.html" hreflang="en">EN</a><span>/</span><a href="%s.html" class="on" aria-current="true">PT</a>' % (p['slug'], p['slug'])
    head = re.sub(r'<div class="lang">.*?</div>', '<div class="lang">%s</div>' % sw, head, count=1, flags=re.S)

    out = [head]
    # 2. hero
    out.append('<section class="page-hero case-hero guides"><span class="pill eyebrow">%s</span><div class="wrap">'
               '<h1>%s</h1><p class="lead">%s</p><dl class="case-meta"><div><dt>%s</dt><dd>%s</dd></div>'
               '<div><dt>%s</dt><dd>%s</dd></div></dl></div></section>'
               % (e(p['tag'][lang]), e(title), e(desc), t['client'], e(p['client'][lang]),
                  t['services'], ' · '.join(e(x) for x in p['services'][lang])))
    # 3. cover
    out.append('<section class="case-cover"><div class="wrap">%s</div></section>'
               % picture(p['cover']['file'], p['cover']['alt'][lang], 'r169', up))
    # 4. overview (centered: star, pill, story)
    out.append('<section class="case-ov-s"><div class="wrap case-ov"><span class="pill">%s</span>'
               '<div class="case-text">%s</div></div></section>'
               % (t['overview'], ''.join('<p>%s</p>' % e(x) for x in p['overview'][lang])))
    # 6. gallery: every image gets an automatic number and its caption
    g, n = [], 0
    for b in p['gallery']:
        if b['type'] == 'image-side':
            # photo 5:4 beside a text column (short title + caption); "layout": "reverse" puts the text on the left
            it = b['items'][0]
            n += 1
            g.append('<div class="g-side%s"><figure class="g-side-img">%s</figure><div class="g-side-txt"><h3>%s</h3><p>%s</p></div></div>'
                     % (' reverse' if b.get('layout') == 'reverse' else '',
                        picture(it['src'], it['alt'][lang], ratio_of(b, it), up), e(it['title'][lang]), e(it['caption'][lang])))
            continue
        figs = []
        for it in b['items']:
            n += 1
            figs.append('<figure class="g-fig">%s<figcaption><span class="g-num">%02d</span><span class="g-cap">%s</span></figcaption></figure>'
                        % (picture(it['src'], it['alt'][lang], ratio_of(b, it), up), n, e(it['caption'][lang])))
        cls = b['type'][6:] + (' ' + b['layout'] if b.get('layout') else '')
        g.append('<div class="g-%s"%s>%s</div>' % (cls, fit_cols(b) if b.get('layout') == 'fit' else '', ''.join(figs)))
    out.append('<section class="case-gal"><div class="wrap"><div class="head"><span class="pill">%s</span></div>'
               '<div class="gallery">%s</div></div></section>' % (t['gallery_pill'], ''.join(g)))
    # 7. next projects (circular)
    k = [x['slug'] for x in allp].index(p['slug'])
    nxt = [allp[(k + 1) % len(allp)], allp[(k + 2) % len(allp)]]
    out.append('<section class="case-next"><div class="wrap"><div class="head"><span class="pill">%s</span>'
               '<div class="trow"><h2>%s</h2></div></div><div class="grid g2 next-grid">%s</div>'
               '<div class="btns" style="margin-top:40px"><a class="btn out" href="%s">%s%s</a></div></div></section>'
               % (t['next'], t['continue'], ''.join(card(x, lang, allp.index(x), up) for x in nxt),
                  '../work.html', t['back'], DOTS))
    # 8. CTA + footer
    out.append(prefix(tail))
    s = ''.join(out)
    return s


def main():
    allp = sorted((json.load(open(f, encoding='utf-8')) for f in glob.glob(os.path.join(ROOT, 'content', 'projects', '*.json'))),
                  key=lambda x: x['order'])
    for lang, d in (('en', 'projects'), ('pt', 'pt/projects')):
        os.makedirs(os.path.join(ROOT, d), exist_ok=True)
        for p in allp:
            open(os.path.join(ROOT, d, p['slug'] + '.html'), 'w', encoding='utf-8').write(page(p, allp, lang))
    print('projects updated:', ', '.join(p['slug'] for p in allp))


if __name__ == '__main__':
    main()
