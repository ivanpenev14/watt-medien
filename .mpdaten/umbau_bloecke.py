#!/usr/bin/env python3
"""Prüfseite umbauen (Ivan 11.12.): pro Video ein aufklappbarer Block, nur eine Fassung je Medium."""
import re, sys
src, dst = sys.argv[1], sys.argv[2]
h = open(src).read()

def ende(s, i, tag):
    d = 0
    for m in re.finditer(r'<%s\b|</%s>' % (tag, tag), s[i:]):
        d += 1 if not m.group().startswith('</') else -1
        if d == 0: return i + m.end()
    raise ValueError(tag)

def elem(s, start_pat, tag):
    i = s.find(start_pat); assert i >= 0, start_pat
    return i, ende(s, i, tag)

def drop_divs(s, cls_pat):
    while True:
        m = re.search(r'<div class="%s' % cls_pat, s)
        if not m: return s
        e = ende(s, m.start(), 'div'); s = s[:m.start()] + s[e:]

def vkey(title):
    m = re.match(r'(?:Video|Short|Slider zu Video)\s+(\d+)', title)
    if m: return m.group(1)
    if re.match(r'(Sondervideo|Short E2|Slider zum Sondervideo)', title): return 'E2'
    return None

# Teile holen
wi = h.find('<div class="wrap">'); we = ende(h, wi, 'div')
wrap = h[wi:we]
hd = wrap[:wrap.find('<nav class="box links"')]
ni, ne = elem(wrap, '<nav class="box links"', 'nav'); nav = wrap[ni:ne]
ui, ue = elem(wrap, '<section class="box" id="uebersicht">', 'section'); ueb = wrap[ui:ue]
ri, re_ = elem(wrap, '<section class="box" id="raus">', 'section'); raus = wrap[ri:re_]
ai, ae = elem(wrap, '<section class="box" id="aufgaben">', 'section'); aufg = wrap[ai:ae]
ki, ke = elem(wrap, '<details class="box" id="kalender">', 'details'); kal = wrap[ki:ke]
pi, pe = elem(wrap, '<section class="box pruef" id="pruefen">', 'section'); pruef = wrap[pi:pe]
li_, le = elem(wrap, '<section class="plan"', 'section'); plan = wrap[li_:le]

# Prüfabschnitte
pk = {}
for m in re.finditer(r'<details class="pkt" id="([^"]+)">', pruef):
    e = ende(pruef, m.start(), 'details'); pk[m.group(1)] = pruef[m.start():e]

# Artikel je Video
arts = {}
order = []
for m in re.finditer(r'<article id="(t-[^"]+)"', plan):
    e = ende(plan, m.start(), 'article'); a = plan[m.start():e]
    t = re.search(r'<h3>([^<]*)</h3>', a).group(1); k = vkey(t); assert k, t
    arts.setdefault(k, []).append(a)

def schlank(a, mit_pruef):
    # IG/TT: nur Zeit, Status, Text; keine Video- und Bildfassungen
    def col(m):
        c = m.group(0)
        if 'col-youtube' in c[:40] and not mit_pruef: return c
        c = drop_divs(c, 'vid'); c = drop_divs(c, r'imgs') if 'col-youtube' not in c[:40] else c
        c = re.sub(r'<p class="notiz">(?:Hier die ersten 6 Sekunden|Nur der Schluss dieser Fassung).*?</p>', '', c, flags=re.S)
        return c
    out = ''; pos = 0
    for m in re.finditer(r'<div class="col col-[a-z]+">', a):
        if m.start() < pos: continue
        e = ende(a, m.start(), 'div'); out += a[pos:m.start()] + col(type('M', (), {'group': lambda s, i=0, c=a[m.start():e]: c})())
        pos = e
    out = out + a[pos:]
    return re.sub(r'<a class="tolink"[^>]*>.*?</a>', '', out, flags=re.S) if mit_pruef else out

# Übersicht-Einträge
bl = []
for m in re.finditer(r'<li class="ue ([^"]*)"><a href="#([^"]+)">(.*?)</a></li>', ueb, re.S):
    cls, href, inner = m.groups()
    if href.startswith('pruefen-video'): k = href[len('pruefen-video'):]
    else:
        a = re.search(r'<article id="%s".*?<h3>([^<]*)</h3>' % re.escape(href), plan, re.S); k = vkey(a.group(1))
    bl.append((k, cls, inner))
keys = [b[0] for b in bl]
assert len(set(keys)) == len(keys), keys

def block(k, cls, inner):
    pid = 'pruefen-video' + k
    st = re.search(r'st-([a-z]+)', cls).group(0)
    teile = []
    if pid in pk:
        p = pk[pid]
        sm = re.search(r'<summary>(.*?)</summary>', p, re.S)
        frist = re.search(r'<span class="frist">(.*?)</span>', sm.group(1), re.S)
        body = p[sm.end():p.rfind('</details>')]
        while '<div class="pterm">' in body:
            i = body.find('<div class="pterm">'); body = body[:i] + body[ende(body, i, 'div'):]
        if frist: teile.append('<p class="vfrist">%s</p>' % frist.group(1))
        teile.append(body)
    roh = arts.get(k, [])
    story = None
    if roh:
        i = roh[0].find('<div class="col col-instagram">')
        if i >= 0:
            f = re.search(r'<div class="imgs hoch"><figure><img src="([^"]+)"', roh[0][i:ende(roh[0], i, 'div')])
            story = f and f.group(1)
    a = [schlank(x, pid in pk) for x in roh]
    if pid in pk and a:
        f = re.search(r'<div class="imgs"><figure><img src="([^"]+)"', a[0])
        if f and teile and '<div class="pextra">' in teile[-1]:
            teile[-1] = teile[-1].replace('<div class="pextra">', '<div class="pextra"><figure><img src="%s" alt="Thumbnail A (eingeplant)" loading="lazy"><figcaption>Thumbnail A (eingeplant)</figcaption></figure>' % f.group(1) + ('<figure><img src="%s" alt="Story (Instagram, TikTok-Ankündigung gleich)" loading="lazy"><figcaption>Story (Instagram, TikTok-Ankündigung gleich)</figcaption></figure>' % story if story else ''), 1)
    if a:
        n = len(a)
        teile.append('<details class="tbox"%s><summary>Termine und Beitragstexte (%d %s)</summary><div class="termine">%s</div></details>'
                     % ('' if pid in pk else ' open', n, 'Post' if n == 1 else 'Posts', ''.join(a)))
    bid = pid if pid in pk else 'video-' + k
    return '<details class="vb %s" id="%s"><summary>%s</summary><div class="vbin">%s</div></details>' % (st, bid, inner, ''.join(teile))

offen, fertig = [], []
for k, cls, inner in bl:
    (fertig if 'st-done' in cls else offen).append(block(k, cls, inner))
# Weihnachts-Short
w = pk.get('vorschau-weihnachtsshort')
if w:
    sm = re.search(r'<summary>(.*?)</summary>', w, re.S)
    t = re.sub(r'<[^>]+>', ' ', sm.group(1)); t = re.sub(r'\s+', ' ', t).strip()
    inner = '<span class="ud"><b>Fr</b> 25.12.</span><span class="ut"><b>Weihnachts-Short</b><small>%s</small></span><span class="pill st-prod">Vorschau, noch ohne Stimme</span>' % t
    offen.append('<details class="vb st-prod" id="vorschau-weihnachtsshort"><summary>%s</summary><div class="vbin">%s</div></details>' % (inner, w[sm.end():w.rfind('</details>')]))
fertig.reverse()
videos = ('<section class="box" id="videos"><div class="boxhead"><h2>Videos</h2></div>'
          '<p class="ptext">Ein Block pro Video. Aufklappen zeigt alles dazu: Video, Shorts, Thumbnails, Slider, Termine und Texte. Je Short nur eine Fassung.</p>'
          '<div class="vlist">%s</div>'
          '<details class="archiv"><summary>Erschienen (%d Videos)</summary><div class="vlist">%s</div></details></section>') % (''.join(offen), len(fertig), ''.join(fertig))

def zu(sec, tag, titel):
    # section → zugeklappter details-Block
    body = sec[sec.find('>') + 1:sec.rfind('</%s>' % tag)]
    body = re.sub(r'<div class="boxhead"><h2>.*?</h2></div>', '', body, count=1, flags=re.S)
    return body, titel
ab, _ = zu(aufg, 'section', '')
nb = nav[nav.find('>') + 1:nav.rfind('</nav>')]
nb = re.sub(r'<h2>.*?</h2>', '', nb, count=1, flags=re.S)
unten = ('<details class="box" id="aufgaben"><summary><h2>Deine Aufgaben</h2></summary>%s</details>' % ab +
         '<details class="box links" id="links"><summary><h2>Alle Seiten</h2></summary>%s</details>' % nb)

hd = re.sub(r'(<header>.*?<p[^>]*>).*?(</p>)', lambda m: m.group(1) + 'Ein Block pro Video: aufklappen, und alles dazu ist da. Oben die nächsten 7 Tage. Zeiten Schweizer Zeit.' + m.group(2), hd, count=1, flags=re.S)
hd = re.sub(r'(Diese Fassung ist vom <b>)[^<]*(</b>)', r'\g<1>' + sys.argv[3] + r'\g<2>', hd)
neu = hd + raus + videos + kal + unten + '</div>'
h = h[:wi] + neu + h[we:]
# Filter-Logik: nichts mehr ausblenden
h = h.replace('var zeit="kommend",st=null;', 'var zeit="alle",st=null;')
# Sprungmarken in zugeklappten Blöcken öffnen
js = ('<script>(function(){function oeffne(id){var e=document.getElementById(id);if(!e)return false;'
      'for(var p=e;p;p=p.parentElement)if(p.tagName==="DETAILS")p.open=true;e.scrollIntoView({block:"start"});return true}'
      'document.addEventListener("click",function(ev){var a=ev.target.closest(\'a[href^="#"]\');if(!a)return;var id=decodeURIComponent(a.getAttribute("href").slice(1));'
      'if(id&&oeffne(id)){ev.preventDefault();try{history.replaceState(null,"","#"+id)}catch(e){}}});'
      'window.addEventListener("load",function(){if(location.hash)oeffne(decodeURIComponent(location.hash.slice(1)))});})();</script>')
h = h.replace('</body>', js + '</body>')
css = ('<style>.vlist{display:flex;flex-direction:column;gap:6px}'
       'details.vb>summary{display:grid;grid-template-columns:4.2em minmax(0,1fr) auto;gap:4px 10px;align-items:center;padding:8px 10px;border-radius:10px;border:1px solid var(--line);border-left:4px solid var(--pc);list-style:none;background:var(--card)}'
       'details.vb>summary::-webkit-details-marker{display:none}details.vb>summary:hover{background:var(--accbg)}'
       'details.vb[open]>summary{border-color:var(--acc);border-left-color:var(--pc)}'
       'details.vb .ut{display:flex;flex-direction:column;min-width:0}details.vb .ut small{color:var(--mut);font-weight:400}'
       'details.vb .ud{font-weight:400}'
       '.vbin{display:flex;flex-direction:column;gap:12px;padding:12px 2px 18px}'
       '.vfrist{margin:0;font-weight:600;color:var(--acc)}'
       'details.archiv>summary,details.tbox>summary{padding:8px 2px}'
       'details.archiv[open]>.vlist{margin-top:6px}details.vb.st-done{opacity:.85}'
       'details.vb>summary .pill{white-space:normal;text-align:right}@media (max-width:640px){details.vb>summary{grid-template-columns:4.2em minmax(0,1fr)}details.vb>summary .pill{grid-column:2;text-align:left;justify-self:start}}'
       '</style>')
h = h.replace('</head>', css + '</head>', 1)
open(dst, 'w').write(h)
print('offen', len(offen), 'fertig', len(fertig), 'artikel', sum(len(v) for v in arts.values()), 'zu', len(h))
