#!/usr/bin/env python3
"""Build whatatrip-donor-wall/impact-page/impact-block.html from the design mockup (Main.dc.html).
Usage: build_impact.py MOCKUP OUT IMG_SHA"""
import re, sys

src, out, sha = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(src, encoding='utf-8').read()
IMG = 'https://cdn.jsdelivr.net/gh/nirvanmullick/whatatrip-donor-wall@%s/impact-page/img/' % sha
BLOBS = {
    '/_blob/1f4aaa7f198aa9c7a5f19ccc6c2b22cd': IMG + 'impact-hero-desert.jpg',
    '/_blob/ed73362c81913dec307a1b3c617ba72f': IMG + 'impact-rick-face.jpg',
    '/_blob/5983b27dafe378e30983894be22abca6': IMG + 'impact-arcturus.jpg',
    '/_blob/a734f2f47de4c8b6e28e4d1d91b97a74': IMG + 'truthnotdare-logo.webp',
}

# ---- CSS: scope every rule to #wat-imp
css = s[s.index('<style>') + 7:s.index('</style>')]
fonts = re.search(r'<link href="https://fonts.googleapis.com[^>]+>', s).group(0)

def scope_sel(sel):
    out = []
    for part in sel.split(','):
        p = part.strip()
        if p in ('body', 'html'):
            continue
        out.append('#wat-imp' if p == ':root' else '#wat-imp ' + p)
    return ','.join(out)

def scope(block):
    res, i = [], 0
    while i < len(block):
        j = block.find('{', i)
        if j < 0:
            break
        head = block[i:j].strip()
        if head.startswith('@media') or head.startswith('@supports'):
            depth, k = 1, j + 1
            while depth:
                depth += {'{': 1, '}': -1}.get(block[k], 0); k += 1
            res.append(head + '{' + scope(block[j + 1:k - 1]) + '}')
            i = k
        elif head.startswith('@keyframes'):
            depth, k = 1, j + 1
            while depth:
                depth += {'{': 1, '}': -1}.get(block[k], 0); k += 1
            res.append(block[i:k].strip())
            i = k
        else:
            k = block.index('}', j)
            sel = scope_sel(head)
            if sel:
                res.append(sel + '{' + block[j + 1:k] + '}')
            i = k + 1
    return '\n'.join(res)

css = scope(css)
css += '''
#wat-imp{position:relative;box-sizing:border-box;-webkit-font-smoothing:antialiased}
#wat-imp *,#wat-imp *::before,#wat-imp *::after{box-sizing:border-box}
#wat-imp img{max-width:100%}
#wat-imp section[id],#wat-imp #numbers{scroll-margin-top:calc(var(--wat-hh,60px) + 64px)}
#wat-imp .gift2{flex:none;overflow:visible}
@media(max-width:820px){#wat-imp .mhead{grid-template-columns:minmax(0,1fr)!important;padding:28px!important;gap:16px!important}#wat-imp .gift2{justify-self:center;width:160px;height:auto}}
#wat-imp .fmr{background:#ece7f7;border-radius:8px;color:#1b1526}
#wat-imp .fmr summary{list-style:none;cursor:pointer;display:flex;align-items:center;justify-content:space-between;gap:12px;padding:10px 14px;min-height:44px;border-radius:8px}
#wat-imp .fmr summary::-webkit-details-marker{display:none}
#wat-imp .fmr summary:focus-visible{outline:2px solid #6152a0;outline-offset:2px}
#wat-imp .fmc{flex:none;width:9px;height:9px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:rotate(45deg) translate(-2px,-2px);transition:transform .25s;opacity:.7}
#wat-imp .fmr[open] .fmc{transform:rotate(-135deg) translate(-2px,-2px)}
#wat-imp .fmr p{margin:0;padding:0 14px 12px;font-size:15px;line-height:1.5;color:#4a4160}
#wat-imp .fmd{background:#1b1526;color:#fff}
#wat-imp .fmd b{color:#f1d28a}
#wat-imp .fmd p{color:#d9d3ea}
#wat-imp .fm1{margin:0 45% 0 0}#wat-imp .fm2{margin:0 28% 0 5%}#wat-imp .fm3{margin:0 10% 0 10%}#wat-imp .fm4{margin:0 0 0 15%}
@media(max-width:820px){#wat-imp .fm1{margin:0 12% 0 0}#wat-imp .fm2{margin:0 8% 0 4%}#wat-imp .fm3{margin:0 4% 0 8%}#wat-imp .fm4{margin:0 0 0 12%}}
@media(prefers-reduced-motion:reduce){#wat-imp .fmc{transition:none}}
#wat-imp .ttl{font-family:Anton,Impact,sans-serif!important}
#wat-imp h1,#wat-imp h2,#wat-imp h3,#wat-imp h4{color:inherit}
#wat-imp .sb{top:var(--wat-hh,60px)!important;z-index:40!important}
#wat-imp .seg{position:relative;display:flex;align-items:stretch;background:#2a2238;border:1px solid #3a3245;border-radius:999px;padding:4px;max-width:100%;min-width:0}
#wat-imp .seg a{position:relative;z-index:1;display:flex;align-items:center;justify-content:center;min-height:40px;padding:0 18px;border-radius:999px;color:#cfc8e6;font-weight:700;font-size:15px;white-space:nowrap;text-decoration:none;transition:color .3s}
#wat-imp .seg a:hover,#wat-imp .seg a.on{color:#fff}
#wat-imp .seg a:focus-visible{outline:2px solid #f1d28a;outline-offset:2px}
#wat-imp .seg .ind{position:absolute;top:4px;bottom:4px;left:0;width:0;border-radius:999px;background:#6152a0;opacity:0;transition:transform .4s cubic-bezier(.3,.7,.3,1),width .4s cubic-bezier(.3,.7,.3,1),opacity .3s}
#wat-imp .seg .ls{display:none}
@media(max-width:600px){#wat-imp .seg a{padding:0 14px;font-size:14px}#wat-imp .seg .lf{display:none}#wat-imp .seg .ls{display:inline}}
@media(max-width:380px){#wat-imp .seg a{padding:0 10px;font-size:13px}}
@media(prefers-reduced-motion:reduce){#wat-imp .seg .ind{transition:none}}
#wat-imp .pies .psl{transition:transform .35s cubic-bezier(.3,.7,.3,1),opacity .25s,filter .25s;cursor:pointer}#wat-imp .pies .psl.on{filter:drop-shadow(0 6px 14px rgba(27,21,38,.28)) brightness(1.06)}#wat-imp .pie>span{transition:opacity .25s;border-radius:8px;pointer-events:none}#wat-imp .pie>span:focus-visible{outline:2px solid #1b1526;outline-offset:4px}
#wat-imp .piepop{width:min(460px,100%);margin:0 auto;border-radius:12px;padding:0 18px;font-size:15px;line-height:1.45;text-align:left;max-height:0;opacity:0;overflow:hidden;transform:translateY(-6px);transition:opacity .3s,transform .3s,max-height .35s,padding .3s,margin .3s}#wat-imp .piepop.on{max-height:260px;opacity:1;transform:none;padding:14px 18px;margin-top:14px;box-shadow:0 10px 26px rgba(27,21,38,.18)}#wat-imp .piepop b{display:block;margin-bottom:4px;font-size:16px}#wat-imp .piepop span{display:block;opacity:.92}#wat-imp .pkey{display:grid;grid-template-columns:6px minmax(0,1fr) auto;gap:14px;align-items:start;padding:12px 14px 12px 0;border-radius:10px;background:#f6f3fc;cursor:pointer;transition:background .2s,opacity .2s,box-shadow .2s;outline:none}#wat-imp .pkey .pkc{align-self:stretch;width:6px;border-radius:0 4px 4px 0;background:var(--k)}#wat-imp .pkey.on{background:#ece7f7;box-shadow:inset 0 0 0 2px var(--k)}#wat-imp .pkey.dim{opacity:.55}#wat-imp .pkey:focus-visible{box-shadow:inset 0 0 0 2px #1b1526}#wat-imp .pconn{position:absolute;left:0;top:0;width:100%;height:100%;pointer-events:none;overflow:visible;opacity:0;transition:opacity .2s}#wat-imp .pconn.on{opacity:1}#wat-imp .pconn path{fill:none;stroke-width:2;stroke-dasharray:5 4}@media(prefers-reduced-motion:reduce){#wat-imp .pies .psl,#wat-imp .piepop{transition:none}}
@media(max-width:600px){#wat-imp .pie .pb{display:none!important}#wat-imp .pie>span .ttl{font-size:30px!important}#wat-imp .pie>span>span:nth-child(2){font-size:12px!important}#wat-imp .pie>span{width:100px!important}}
#header{position:fixed!important;top:0;left:0;right:0;z-index:1000;background:#1b1526!important}
#wat-imp h1,#wat-imp h2,#wat-imp h3{letter-spacing:.01em}
'''

# ---- markup
a = s.index("<div style=\"font-family:'Source Sans 3'")
b = s.index('</x-dc>')
body = s[a:b].rstrip()
body = re.sub(r'<!-- SITE NAV -->.*?</header>\s*', '', body, flags=re.S)
body = re.sub(r'<footer style="background:#120e1a.*?</footer>\s*', '', body, flags=re.S)
for k, v in BLOBS.items():
    body = body.replace(k, v)
    css = css.replace(k, v)
# real links
body = body.replace('<a href="#top" style="font-weight:700;color:#6152a0">See the full budget', '<a href="/budget" style="font-weight:700;color:#6152a0">See the full budget')
body = body.replace('<a href="#top" style="display:flex;flex-direction:column;gap:10px;text-decoration:none;color:#fff;background:rgba(18,14,26,.85);border:1px solid #3a3150;border-radius:12px;padding:24px;border-top:4px solid #f1d28a">',
                    '<a href="/donate" style="display:flex;flex-direction:column;gap:10px;text-decoration:none;color:#fff;background:rgba(18,14,26,.85);border:1px solid #3a3150;border-radius:12px;padding:24px;border-top:4px solid #f1d28a">')
body = body.replace('<a href="#top" style="color:#fff">Start your own fundraiser</a>', '<a href="/donate" style="color:#fff">Start your own fundraiser</a>')
body = body.replace('<a href="#top" style="color:#fff">Host a fundraiser event</a>', '<a href="/contact" style="color:#fff">Host a fundraiser event</a>')
body = body.replace('<a href="#top" style="color:#fff">Make a matching challenge</a>', '<a href="/matching" style="color:#fff">Make a matching challenge</a>')
body = body.replace('<section id="top" class="hero">', '<section id="impact-top" class="hero">')
# live raised bar
body = body.replace('<div style="width:21%;background:#6152a0', '<div data-imp="raised" style="width:21%;background:#6152a0')
body = body.replace('<div style="width:22%;background:#9a8fd0', '<div data-imp="rough" style="width:22%;background:#9a8fd0')
body = body.replace('<div style="width:57%;background:#d9d3ec', '<div data-imp="final" style="width:57%;background:#d9d3ec')
body = re.sub(r'<p style="margin:6px 0 0;font-size:14px;color:#4a4160">About \$342K raised \(sample figure\).*?</p>',
              '<p data-imp="note" style="margin:6px 0 0;font-size:14px;color:#4a4160">$700K for the rough cut &#183; $915K for the final cut.</p>', body)
assert 'sample figure' not in body and '#top"' not in body, 'leftover placeholder'
assert '/_blob/' not in body + css

js = r'''<script>
(function () {
  var root = document.getElementById('wat-imp'); if (!root) return;
  /* full width inside the Squarespace content column */
  function bleed() {
    root.style.marginLeft = '0px'; root.style.width = 'auto';
    var w = document.documentElement.clientWidth, l = root.getBoundingClientRect().left;
    root.style.width = w + 'px'; root.style.marginLeft = (-l) + 'px';
  }
  /* phones fire resize while scrolling (the address bar slides in and out): only re-fit when the width really changes,
     otherwise the whole page re-lays out mid-scroll and the images seem to reload */
  var lastW = 0;
  var refit = function () { var w = document.documentElement.clientWidth; if (w === lastW) return; lastW = w; bleed(); };
  refit(); window.addEventListener('resize', refit); setTimeout(function () { lastW = 0; refit(); }, 400);
  /* the site menu stays pinned on this page; the Campaign / Model switch pins just under it */
  function hh() { var h = document.getElementById('header'); if (h) document.documentElement.style.setProperty('--wat-hh', h.offsetHeight + 'px'); }
  hh(); window.addEventListener('resize', hh); setTimeout(hh, 400);
  /* submenu: a highlight slides to the section you are in */
  var seg = root.querySelector('.seg'), ind = seg && seg.querySelector('.ind');
  if (seg && ind) {
    var links = [].slice.call(seg.querySelectorAll('a[data-s]')), cur = null;
    var mark = function () {
      var line = (document.getElementById('header') ? document.getElementById('header').offsetHeight : 0) + 61 + 80, on = null;
      links.forEach(function (a) { var s = root.querySelector('#' + a.getAttribute('data-s')); if (s && s.getBoundingClientRect().top <= line) on = a; });
      if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 4) on = links[links.length - 1];
      if (on === cur && !mark.f) return; cur = on; mark.f = false;
      links.forEach(function (a) { a.classList.toggle('on', a === on); if (a === on) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
      if (!on) { ind.style.opacity = '0'; return; }
      ind.style.opacity = '1'; ind.style.width = on.offsetWidth + 'px'; ind.style.transform = 'translateX(' + on.offsetLeft + 'px)';
    };
    window.addEventListener('scroll', mark, { passive: true });
    window.addEventListener('resize', function () { mark.f = true; mark(); });
    setTimeout(function () { mark.f = true; mark(); }, 450); mark.f = true; mark();
  }
  /* /impact#model or #campaign: the block arrives after the page, so jump once it is here */
  if (location.hash && /^#[\w-]+$/.test(location.hash)) {
    var t = document.querySelector(location.hash);
    if (t && root.contains(t)) setTimeout(function () { t.scrollIntoView(); }, 60);
  }
  /* the gift: hover anywhere on its card and the big gift holds the little one out; it opens its
     eyes, smiles, blinks, closes them again; leave and it is pulled back in. Phones have no
     hover, so there it happens when the card scrolls into view. */
  var gift = root.querySelector('svg.gift');
  if (gift) {
    var gbox = gift.closest('a') || gift.parentElement;
    var gon = function (v) { gift.classList.toggle('go', v); };
    if (window.matchMedia && matchMedia('(hover: hover)').matches) {
      gbox.addEventListener('mouseenter', function () { gon(true); });
      gbox.addEventListener('mouseleave', function () { gon(false); });
      gbox.addEventListener('focusin', function () { gon(true); });
      gbox.addEventListener('focusout', function () { gon(false); });
    } else if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (es) { es.forEach(function (e) { gon(e.intersectionRatio > 0.6); }); }, { threshold: [0, 0.6, 1] }).observe(gbox);
    }
  }
  /* pie: hover a slice or its key to light both up; a line joins the key to its slice, and after
     a short pause an explanation in the slice's own colour opens under the pie (never over it) */
  var pie = root.querySelector('.pie'), card = root.querySelector('.piecard');
  if (pie && card) {
    var SL = [
      { a: 0, b: 180, c: '#8796ca', ink: '#1b1526', t: 'Creative team · 50%', d: 'Traditionally, 50% of a film’s equity goes to the creative side: the director, producers and creative team.' },
      { a: 180, b: 273.6, c: '#33697f', ink: '#fff', t: 'Filmmaker sweat equity pool · 26%', d: 'Set aside for the filmmaking team, who have put in cash, sweat equity and deferred pay over 12 years as their investment in the film. (53% of the budget.)' },
      { a: 273.6, b: 360, c: '#6152a0', ink: '#fff', t: 'Philanthropic donor equity pool · 24%', d: 'Raised as tax-deductible gifts, this pool earns equity in proportion to the share of the film it funds (47% of the budget). If the film makes a profit, that share funds our social impact campaign, with the potential for up to a 25% return above the original gifts.' }
    ];
    var slices = [].slice.call(pie.querySelectorAll('.psl'));
    var labs = [].slice.call(pie.querySelectorAll(':scope > span'));
    var keys = [].slice.call(card.querySelectorAll('.pkey'));
    var pop = root.querySelector('.piepop');
    var NS = 'http://www.w3.org/2000/svg';
    var conn = document.createElementNS(NS, 'svg'); conn.setAttribute('class', 'pconn'); conn.setAttribute('aria-hidden', 'true');
    var line = document.createElementNS(NS, 'path'), dot = document.createElementNS(NS, 'circle');
    dot.setAttribute('r', '5'); conn.appendChild(line); conn.appendChild(dot); card.appendChild(conn);
    var act = -1, popT = null, POP_DELAY = 650;
    var mid = function (i) { return (SL[i].a + SL[i].b) / 2 * Math.PI / 180; };
    var draw = function (i) {
      conn.classList.remove('on');
      if (i < 0 || !keys[i] || window.innerWidth < 821) return;
      var cr = card.getBoundingClientRect(), kr = keys[i].getBoundingClientRect(), pr = pie.getBoundingClientRect();
      var l = labs[i] ? labs[i].querySelector('.ttl') || labs[i] : null, lr = l ? l.getBoundingClientRect() : pr;
      var x0 = kr.left - cr.left - 6, y0 = kr.top - cr.top + 14;
      var ax = lr.right - cr.left + 6, ay = lr.top - cr.top + lr.height / 2;
      var bend = pr.right - cr.left + 24;
      line.setAttribute('d', 'M' + x0 + ' ' + y0 + ' L' + bend + ' ' + y0 + ' L' + ax + ' ' + ay);
      line.setAttribute('stroke', SL[i].c === '#8796ca' ? '#5b6fae' : SL[i].c);
      dot.setAttribute('cx', ax); dot.setAttribute('cy', ay); dot.setAttribute('fill', SL[i].c === '#8796ca' ? '#5b6fae' : SL[i].c);
      conn.setAttribute('viewBox', '0 0 ' + cr.width + ' ' + cr.height);
      conn.classList.add('on');
    };
    var openPop = function (i) {
      pop.style.background = SL[i].c; pop.style.color = SL[i].ink;
      pop.innerHTML = '<b>' + SL[i].t + '</b><span>' + SL[i].d + '</span>';
      pop.classList.add('on');
    };
    var pshow = function (i, now, noPop) {
      clearTimeout(popT);
      if (i !== act) {
        act = i;
        slices.forEach(function (sl, j) {
          var on = i === j, k = mid(j);
          sl.style.opacity = (i < 0 || on) ? '1' : '.38';
          sl.style.transform = on ? 'translate(' + (Math.sin(k) * 12).toFixed(1) + 'px,' + (-Math.cos(k) * 12).toFixed(1) + 'px)' : '';
          sl.classList.toggle('on', on);
        });
        labs.forEach(function (l, j) { l.style.opacity = (i < 0 || i === j) ? '1' : '.4'; });
        keys.forEach(function (k, j) { k.classList.toggle('on', i === j); k.classList.toggle('dim', i >= 0 && i !== j); });
        pop.classList.remove('on');
      }
      draw(i);
      if (i < 0 || noPop) return;
      if (now) openPop(i); else popT = setTimeout(function () { if (act === i) openPop(i); }, POP_DELAY);
    };
    var hit = function (e) {
      var r = pie.getBoundingClientRect(), cx = r.left + r.width / 2, cy = r.top + r.height / 2, dx = e.clientX - cx, dy = e.clientY - cy, d = Math.sqrt(dx * dx + dy * dy);
      if (d > r.width / 2 + 12 || d < r.width * 0.18) return -1;
      var deg = (Math.atan2(dx, -dy) * 180 / Math.PI + 360) % 360;
      for (var i = 0; i < SL.length; i++) if (deg >= SL[i].a && deg < SL[i].b) return i;
      return -1;
    };
    var mouse = function (e) { return !(e.sourceCapabilities && e.sourceCapabilities.firesTouchEvents) && e.pointerType !== 'touch'; };
    pie.addEventListener('mousemove', function (e) { if (!mouse(e)) return; var i = hit(e); if (i !== act) pshow(i); });
    pie.addEventListener('mouseleave', function () { pshow(-1); });
    pie.addEventListener('click', function (e) { if (e.pointerType === 'mouse') return; var i = hit(e); pshow(i === act ? -1 : i, true); });
    keys.forEach(function (k, i) {
      k.addEventListener('mouseenter', function () { pshow(i, false, true); });
      k.addEventListener('mouseleave', function () { pshow(-1); });
      k.addEventListener('focus', function () { pshow(i, true); });
      k.addEventListener('blur', function () { if (act === i) pshow(-1); });
      k.addEventListener('click', function () { pshow(i === act ? -1 : i, true); });
    });
    labs.forEach(function (l, i) {
      l.tabIndex = 0; l.setAttribute('role', 'button'); l.setAttribute('aria-describedby', 'wat-piepop');
      l.addEventListener('focus', function () { if (l.matches(':focus-visible')) pshow(i, true); });
      l.addEventListener('blur', function () { if (act === i) pshow(-1); });
    });
    window.addEventListener('resize', function () { draw(act); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && act >= 0) pshow(-1); });
    document.addEventListener('click', function (e) { if (act >= 0 && !pie.contains(e.target) && !keys.some(function (k) { return k.contains(e.target); })) pshow(-1); });
    pie.style.cursor = 'pointer';
  }
  /* the note's donor figures come from the donor wall itself (impact-page/donor-summary.json,
     refreshed by the scrape workflow each time the donor list updates) so they always match /donors */
  function dsum(d) {
      var n = root.querySelector('[data-imp="donors"]'), t = root.querySelector('[data-imp="top"]'), l = root.querySelector('[data-imp="toplink"]');
      if (n && d && d.donors > 0) n.textContent = Number(d.donors).toLocaleString('en-US');
      var td = d && d.top_donor;
      if (t && td && td.given > 0) t.textContent = '$' + Math.round(td.given).toLocaleString('en-US');
      if (l && td && /^[a-z0-9-]+$/.test(td.slug || '')) { l.href = '/donors#donor-' + td.slug; l.title = td.name; }
  }
  /* show the last figures this browser saw straight away, then refresh them quietly */
  try { var dc = JSON.parse(localStorage.getItem('wat-c:dsum') || 'null'); if (dc) dsum(dc); } catch (e) {}
  fetch('https://raw.githubusercontent.com/nirvanmullick/whatatrip-donor-wall/main/impact-page/donor-summary.json?t=' + Date.now(), { cache: 'no-store' })
    .then(function (r) { return r.json(); })
    .then(function (d) { dsum(d); try { localStorage.setItem('wat-c:dsum', JSON.stringify(d)); } catch (e) {} }).catch(function () {});
  /* speed: fetch and decode every picture on the page right away, so nothing is still arriving as you scroll */
  (function () {
    var urls = [];
    [].forEach.call(root.querySelectorAll('img'), function (im) { im.loading = 'eager'; im.decoding = 'async'; if (im.src) urls.push(im.src); });
    [].forEach.call(root.querySelectorAll('[style*="url("]'), function (el) {
      var m = /url\((['"]?)([^'")]+)\1\)/.exec(el.getAttribute('style') || ''); if (m) urls.push(m[2]); });
    window.__watImgs = urls.map(function (u) { var i = new Image(); i.decoding = 'async'; i.src = u; if (i.decode) i.decode().catch(function () {}); return i; });
  })();
  /* the T.R.U.T.H. Not D.A.R.E. buttons shimmer; pause them while they are off screen so scrolling stays smooth */
  if ('IntersectionObserver' in window) {
    var tb = root.querySelectorAll('.tndbtn');
    if (tb.length) { var tio = new IntersectionObserver(function (es) { es.forEach(function (e) { e.target.style.animationPlayState = e.isIntersecting ? 'running' : 'paused'; }); });
      [].forEach.call(tb, function (b) { tio.observe(b); }); }
  }
  /* live philanthropy total: the same sum as /budget (base + Pledge gifts + the matching pool) */
  var PROXY = 'https://script.google.com/macros/s/AKfycby307o55LbT03mbFsh5_bqyxWB9zpLrxXFlDQ0ggTlPn_mV9QaBk3t4DmAqQk9WxRCt/exec';
  var BASE = 75000, POOL = { cap: 135000, startRaised: 112770 }, ROUGH = 700000, FINAL = 915000;
  function k(n) { return '$' + Math.round(n / 1000).toLocaleString('en-US') + 'K'; }
  function show(p) {
    if (typeof p !== 'number' || !isFinite(p) || p < 0) return;
    var raised = BASE + p + Math.max(0, Math.min(BASE + p - POOL.startRaised, POOL.cap));
    var all = ROUGH + FINAL, r = Math.min(raised, all);
    var q = function (sel) { return root.querySelector('[data-imp="' + sel + '"]'); };
    var roughLeft = Math.max(0, ROUGH - r), finalLeft = all - Math.max(r, ROUGH);
    if (q('raised')) { q('raised').style.width = (r / all * 100).toFixed(1) + '%'; q('raised').textContent = k(raised); q('raised').title = k(raised) + ' raised'; }
    if (q('rough')) { q('rough').style.width = (roughLeft / all * 100).toFixed(1) + '%'; q('rough').style.display = roughLeft ? 'flex' : 'none'; q('rough').textContent = k(roughLeft); q('rough').title = k(roughLeft) + ' to finish the rough cut'; }
    if (q('final')) { q('final').style.width = (finalLeft / all * 100).toFixed(1) + '%'; q('final').textContent = k(finalLeft); }
    if (q('note')) q('note').innerHTML = k(raised) + ' raised so far &#183; ' + (roughLeft ? k(roughLeft) + ' to finish the $700K rough cut &#183; ' : 'Rough cut funded &#183; ') + '$915K for the final cut.';
  }
  try { var c = JSON.parse(localStorage.getItem('wat-c:pledge') || 'null'); if (c && typeof c.v === 'number') show(c.v); } catch (e) {}
  fetch(PROXY + '?t=' + Date.now(), { cache: 'no-store' }).then(function (r) { return r.json(); })
    .then(function (d) { if (d && typeof d.raised === 'number') show(d.raised); }).catch(function () {});
})();
</script>'''

html = ('<!-- WHAT A TRIP - /impact page (T.R.U.T.H. Not D.A.R.E. campaign + impact model).\n'
        '     Generated from the design mockup by build_impact.py. Loaded by impact-page/squarespace-loader-block.html.\n'
        '     Direct links: /impact#campaign, /impact#model, /impact#give -->\n'
        + fonts + '\n<style>\n' + css + '\n</style>\n<div id="wat-imp">\n' + body + '\n</div>\n' + js + '\n')
open(out, 'w', encoding='utf-8').write(html)
print('wrote', out, len(html))
