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
#wat-imp .fmw{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(240px,1fr);gap:40px;margin-top:24px;align-items:start}
#wat-imp .fm{display:grid;cursor:pointer;border-radius:10px}
#wat-imp .fm:focus-visible{outline:2px solid #6152a0;outline-offset:6px}
#wat-imp .fmr{position:relative;overflow:hidden;background:#f3f0fa;border:1px solid #d9d3ec;border-radius:8px;color:#1b1526;font-size:16px}
#wat-imp .fmf{position:absolute;left:0;top:0;bottom:0;width:0;background:linear-gradient(90deg,#d9d1ee,#c3b8e6)}
#wat-imp .fmt{position:relative;display:flex;justify-content:space-between;align-items:center;gap:12px;padding:12px 14px;min-height:48px}
#wat-imp .fmt span{min-width:0}
#wat-imp .fma{flex:none;font-variant-numeric:tabular-nums;color:#3a3245}
#wat-imp .fmd{background:#1b1526;border-color:#1b1526;color:#fff}
#wat-imp .fmd b{color:#f1d28a}
#wat-imp .fmd .fma{color:#fff}
#wat-imp .fmstk{display:grid;grid-template-columns:minmax(0,1fr) 88px;gap:16px;align-items:end;padding:4px 14px 16px}
#wat-imp .fmstk .fmbar{order:2}
#wat-imp .fmbar i{position:relative;display:flex!important;align-items:center;justify-content:center;font-style:normal;font-size:12px;font-weight:700;color:#fff;overflow:hidden}
#wat-imp .fmbar .fs1,#wat-imp .fmbar .fs2{box-shadow:inset 0 -1px 0 rgba(255,255,255,.55)}
#wat-imp .fmbar .fs0::after{content:"50%"}#wat-imp .fmbar .fs1::after{content:"26%"}#wat-imp .fmbar .fs2::after{content:"24%"}
#wat-imp .fmbar i.sm::after{content:none}
#wat-imp .fmbar{display:flex;flex-direction:column-reverse;height:var(--fmh,220px);border-radius:4px;background:#3a3245;overflow:hidden}
#wat-imp .fmbar i{display:block;width:100%;height:0;flex:none}
#wat-imp .fmbar .fs0{background:#8796ca}#wat-imp .fmbar .fs1{background:#33697f}#wat-imp .fmbar .fs2{background:#9c8fd6}
#wat-imp .fmk{position:relative;height:30px;margin:-1px 0;z-index:1}
#wat-imp .fmk::before{content:"";position:absolute;top:0;height:20px;left:var(--kx);width:12px;margin-left:-6px;background:#f3f0fa;border:1px solid #d9d3ec;border-top:0;border-bottom:0;opacity:0;transition:opacity .2s}
#wat-imp .fmk::after{content:"";position:absolute;top:19px;left:var(--kx);margin-left:-11px;border-left:11px solid transparent;border-right:11px solid transparent;border-top:11px solid #d9d3ec;opacity:0;transition:opacity .2s,border-top-color .2s}
#wat-imp .fmk.show::before,#wat-imp .fmk.show::after{opacity:1}
#wat-imp .fmk.full::after{border-top-color:#a497d8}
#wat-imp .fmk i{position:absolute;top:0;left:var(--kx);width:10px;margin-left:-5px;height:0;overflow:hidden;background:#b8acdf}
#wat-imp .fmk i::after{content:"";position:absolute;left:0;right:0;top:-20px;height:20px;background:linear-gradient(180deg,rgba(255,255,255,0),rgba(255,255,255,.38),rgba(255,255,255,0))}
#wat-imp .fmf::after{content:"";position:absolute;top:0;bottom:0;left:0;width:45%;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.2),rgba(255,255,255,0));transform:translateX(-100%);opacity:0}
#wat-imp .fmrun .fmf::after{opacity:1;animation:fmwave 5.5s ease-in-out infinite}
#wat-imp .fmrun .fm2 .fmf::after{animation-direction:reverse}
#wat-imp .fmrun .fmk.full i::after{animation:fmdrip 2.8s ease-in-out infinite}
#wat-imp .fmrun .fmbar i{background-image:linear-gradient(0deg,rgba(255,255,255,0) 30%,rgba(255,255,255,.12) 50%,rgba(255,255,255,0) 70%);background-size:100% 220%;animation:fmshine 5.5s ease-in-out infinite}
#wat-imp .fmbar{position:relative}
#wat-imp .fmbar::before{content:"";position:absolute;left:0;right:0;top:0;height:calc(var(--fmh,220px) * var(--fk,1));background:linear-gradient(180deg,rgba(164,151,216,0) 0%,rgba(164,151,216,.14) 50%,rgba(164,151,216,0) 100%);background-size:100% 200%;opacity:0;transition:height .45s,opacity .4s}
#wat-imp .fmrun .fmhas .fmbar::before{opacity:1;animation:fmbeam 5s ease-in-out infinite}
@keyframes fmbeam{from{background-position:0 100%}to{background-position:0 -100%}}
@media(prefers-reduced-motion:reduce){#wat-imp .fmrun .fmhas .fmbar::before{animation:none}}
@keyframes fmwave{to{transform:translateX(230%)}}
@keyframes fmdrip{to{transform:translateY(40px)}}
@keyframes fmshine{from{background-position:0 120%}to{background-position:0 -120%}}
@media(prefers-reduced-motion:reduce){#wat-imp .fmrun .fmf::after,#wat-imp .fmrun .fmk i::after,#wat-imp .fmrun .fmbar i{animation:none}}
#wat-imp .fmdol{margin-top:4px}
#wat-imp .fmdl{font-size:13px;font-weight:700;color:#5b6478;margin-bottom:6px}
#wat-imp .fmdb{display:flex;height:12px;border-radius:3px;overflow:hidden;background:#f3f0fa}
#wat-imp .fmdb i{display:block;height:100%;width:0;transition:width .5s cubic-bezier(.3,.7,.3,1)}
#wat-imp .fmdb i:nth-child(1),#wat-imp .fmdk span:nth-child(1) i{background:#d9d3ec}
#wat-imp .fmdb i:nth-child(2),#wat-imp .fmdk span:nth-child(2) i{background:#c3b8e6}
#wat-imp .fmdb i:nth-child(3),#wat-imp .fmdk span:nth-child(3) i{background:#a99fd0}
#wat-imp .fmdb i:nth-child(4),#wat-imp .fmdk span:nth-child(4) i{background:#6b6478}
#wat-imp .fmdb i:nth-child(5),#wat-imp .fmdk span:nth-child(5) i{background:#1b1526}
#wat-imp .fmdk{display:flex;flex-wrap:wrap;gap:4px 14px;margin-top:8px;font-size:12px;color:#4a4160}
#wat-imp .fmdk span{display:inline-flex;align-items:center;gap:5px;white-space:nowrap}
#wat-imp .fmdk i{display:inline-block;width:9px;height:9px;border-radius:2px}
#wat-imp .fmdk b{font-variant-numeric:tabular-nums}
#wat-imp .fm2 .fmf{left:auto;right:0;background:linear-gradient(270deg,#d9d1ee,#c3b8e6)}
#wat-imp .fm1{margin:0 30% 0 0}#wat-imp .fm2{margin:0 18% 0 6%}#wat-imp .fm3{margin:0 7% 0 12%}#wat-imp .fm4{margin:0 0 0 auto;width:min(100%,400px)}
#wat-imp .fmk1{--kx:calc(70% - 30px)}#wat-imp .fmk2{--kx:calc(12% + 30px)}#wat-imp .fmk3{--kx:calc(100% - 58px)}
#wat-imp .fmside{display:flex;flex-direction:column;gap:10px;min-width:0}
#wat-imp .fmdial{font-size:64px;line-height:1;color:#6152a0;font-variant-numeric:tabular-nums}
#wat-imp .fmsl{width:100%;accent-color:#6152a0;height:32px;margin:0}
#wat-imp .fmticks{display:flex;justify-content:space-between;font-size:13px;color:#5b6478;margin-top:-6px}
#wat-imp .fmplay{align-self:flex-start;min-height:44px;padding:0 22px;border:0;border-radius:999px;background:#6152a0;color:#fff;font:700 16px/1 inherit;font-family:inherit;cursor:pointer}
#wat-imp .fmplay:hover{background:#544594}
#wat-imp .fmplay:focus-visible{outline:2px solid #1b1526;outline-offset:3px}
#wat-imp .fmmsg{margin:4px 0 0;font-size:14px;color:#3a3245;min-height:2.6em}
#wat-imp .fmnote{margin:0;font-size:12px;color:#5b6478}
@media(max-width:820px){#wat-imp .fmw{grid-template-columns:minmax(0,1fr);gap:24px}#wat-imp .fmcard{padding:24px!important}
#wat-imp .fm1{margin:0 12% 0 0}#wat-imp .fm2{margin:0 8% 0 4%}#wat-imp .fm3{margin:0 4% 0 8%}#wat-imp .fm4{margin:0 0 0 auto;width:min(100%,360px)}
#wat-imp .fmk1{--kx:calc(88% - 26px)}#wat-imp .fmk2{--kx:calc(8% + 26px)}#wat-imp .fmk3{--kx:calc(100% - 46px)}
#wat-imp .fmdial{font-size:52px}#wat-imp .fmside{order:-1}#wat-imp .fmt{font-size:15px}}
#wat-imp .fmdw{position:relative}
#wat-imp .fmlive{display:flex;align-items:center;flex-wrap:wrap;gap:12px 20px}
#wat-imp .fmlv{display:flex;flex-direction:column;min-width:0}
#wat-imp .fmlv span{font-size:13px;color:#5b6478}
#wat-imp .fmlv b{font-size:28px;line-height:1.1;color:#1b1526;font-variant-numeric:tabular-nums}
#wat-imp .fmif{display:block;font-size:14px;color:#5b6478;margin:2px 0 4px}
#wat-imp input.fmdial{display:block;width:100%;min-width:0;box-sizing:border-box;padding:0 0 2px;margin:0;border:0;border-bottom:1px dashed #cfc8e6;border-radius:0;background:transparent;color:#6152a0;cursor:text;transition:border-color .2s}
#wat-imp input.fmdial:hover{border-bottom-color:#6152a0}
#wat-imp input.fmdial:focus{outline:2px solid #6152a0;outline-offset:3px;border-bottom-color:transparent}
#wat-imp .fmd .fma.loss{color:#d9d1ee;opacity:1}
#wat-imp .fmpop{position:relative;display:inline-block;max-width:100%;margin:0 0 12px;padding:8px 14px;border-radius:12px;background:#6152a0;color:#fff;font-size:15px;font-weight:600;line-height:1.3;opacity:0;transform:translateY(6px) scale(.96);transform-origin:left bottom;transition:opacity .25s,transform .25s;pointer-events:none}
#wat-imp .fmdw{min-height:calc(64px + 88px)}
#wat-imp .fmpop::after{content:"";position:absolute;left:22px;top:100%;border:7px solid transparent;border-top-color:#6152a0}
#wat-imp .fmpop.on{opacity:1;transform:none}
#wat-imp .fmlg{display:flex;flex-direction:column-reverse;gap:14px;min-width:0}
#wat-imp .fmlg div{display:grid;grid-template-columns:12px minmax(0,1fr);column-gap:8px;align-items:center;align-content:start;min-width:0}
#wat-imp .fmlg i{width:12px;height:12px;border-radius:3px}
#wat-imp .fmlg b{font-size:20px;color:#fff;font-variant-numeric:tabular-nums}
#wat-imp .fmlg span{grid-column:2;font-size:13px;line-height:1.3;color:#d9d3ea}
#wat-imp .fmlg .fmimp b{color:#f1d28a}
#wat-imp .fmd .fma{font-weight:700}
#wat-imp .fmtrack{position:relative}
#wat-imp .fmbe{position:absolute;top:2px;bottom:2px;left:calc(9px + (100% - 18px) * var(--be,.4));width:2px;margin-left:-1px;background:#1b1526;border-radius:1px;pointer-events:none}
#wat-imp .fmzones{display:grid;grid-template-columns:calc(9px + (100% - 18px) * var(--be,.4)) minmax(0,1fr);font-size:12px;line-height:1.3;color:#5b6478;margin-top:-4px}
#wat-imp .fmzones span{padding-right:8px}
#wat-imp .fmzones .fmz2{padding:0 0 0 8px;border-left:2px solid #1b1526;color:#3a3245;font-weight:600}
@media(max-width:600px){#wat-imp .fmstk{grid-template-columns:minmax(0,1fr) 64px;gap:12px;--fmh:190px}#wat-imp .fmlg{gap:10px}}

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
#wat-imp .pies .psl{transition:transform .35s cubic-bezier(.3,.7,.3,1),opacity .25s,filter .25s;cursor:pointer}#wat-imp .pies .psl.on{filter:drop-shadow(0 6px 14px rgba(27,21,38,.28)) brightness(1.06)}#wat-imp .pie>span{transition:opacity .25s,transform .35s cubic-bezier(.3,.7,.3,1);border-radius:8px;pointer-events:none}#wat-imp .pie>span:focus-visible{outline:2px solid #1b1526;outline-offset:4px}
#wat-imp .pkey{display:grid;grid-template-columns:6px minmax(0,1fr) auto;column-gap:14px;row-gap:0;align-items:start;padding:12px 14px 12px 0;border-radius:10px;background:#f6f3fc;cursor:pointer;transition:background .2s,opacity .2s,box-shadow .2s;outline:none}#wat-imp .pkey .pkc{align-self:stretch;width:6px;border-radius:0 4px 4px 0;background:var(--k)}#wat-imp .pkey.on{background:var(--k);color:var(--ink,#fff);box-shadow:0 8px 22px rgba(27,21,38,.16)}#wat-imp .pkey.on *{color:inherit!important}#wat-imp .pkey.on .pkc{background:rgba(255,255,255,.55)}#wat-imp .pkey .pkc{grid-row:1/3}#wat-imp .pkx{grid-column:2/4;display:grid;grid-template-rows:0fr;transition:grid-template-rows .35s cubic-bezier(.3,.7,.3,1),opacity .3s;opacity:0}#wat-imp .pkx>span{overflow:hidden;font-size:15px;line-height:1.45}#wat-imp .pkey.on .pkx{grid-template-rows:1fr;opacity:1}#wat-imp .pkey.on .pkx>span{padding-top:8px}#wat-imp .pkey.dim{opacity:.55}#wat-imp .pkey:focus-visible{box-shadow:inset 0 0 0 2px #1b1526}#wat-imp .pconn{position:absolute;left:0;top:0;width:100%;height:100%;pointer-events:none;overflow:visible;opacity:0;transition:opacity .2s}#wat-imp .pconn.on{opacity:1}#wat-imp .pconn path{fill:none;stroke-width:2;stroke-dasharray:5 4}@media(prefers-reduced-motion:reduce){#wat-imp .pies .psl,#wat-imp .pie>span,#wat-imp .pkx{transition:none}}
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
  var lastH = -1; function hh() { var h = document.getElementById('header'); if (h && h.offsetHeight !== lastH) { lastH = h.offsetHeight; document.documentElement.style.setProperty('--wat-hh', lastH + 'px'); } }
  hh(); window.addEventListener('resize', hh); setTimeout(hh, 400);
  /* submenu: a highlight slides to the section you are in */
  var seg = root.querySelector('.seg'), ind = seg && seg.querySelector('.ind');
  if (seg && ind) {
    var links = [].slice.call(seg.querySelectorAll('a[data-s]')), cur = null;
    var lock = null, lockT = 0;
    var mark = function () {
      if (lock) { clearTimeout(lockT); lockT = setTimeout(function () { lock = null; mark.f = true; mark(); }, 180); return; }
      var line = (document.getElementById('header') ? document.getElementById('header').offsetHeight : 0) + 61 + 80, on = null;
      links.forEach(function (a) { var s = root.querySelector('#' + a.getAttribute('data-s')); if (s && s.getBoundingClientRect().top <= line) on = a; });
      if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 4) on = links[links.length - 1];
      if (on === cur && !mark.f) return; cur = on; mark.f = false;
      links.forEach(function (a) { a.classList.toggle('on', a === on); if (a === on) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
      if (!on) { ind.style.opacity = '0'; return; }
      ind.style.opacity = '1'; ind.style.width = on.offsetWidth + 'px'; ind.style.transform = 'translateX(' + on.offsetLeft + 'px)';
    };
    var put = function (on) {
      cur = on; links.forEach(function (a) { a.classList.toggle('on', a === on); if (a === on) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
      ind.style.opacity = '1'; ind.style.width = on.offsetWidth + 'px'; ind.style.transform = 'translateX(' + on.offsetLeft + 'px)';
    };
    /* a click slides the highlight straight to its item; it ignores the sections scrolled past on the way */
    links.forEach(function (a) { a.addEventListener('click', function () { lock = a; put(a); clearTimeout(lockT); lockT = setTimeout(function () { lock = null; mark.f = true; mark(); }, 1200); }); });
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
    var NS = 'http://www.w3.org/2000/svg';
    var conn = document.createElementNS(NS, 'svg'); conn.setAttribute('class', 'pconn'); conn.setAttribute('aria-hidden', 'true');
    var line = document.createElementNS(NS, 'path'), dot = document.createElementNS(NS, 'circle');
    dot.setAttribute('r', '5'); conn.appendChild(line); conn.appendChild(dot); card.appendChild(conn);
    var act = -1, drawT = 0;
    keys.forEach(function (k, j) { if (SL[j]) k.style.setProperty('--ink', SL[j].ink); });
    labs.forEach(function (l) { l.dataset.t0 = l.style.transform || 'translate(-50%,-50%)'; });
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
    var pshow = function (i) {
      if (i === act) return;
      act = i;
      slices.forEach(function (sl, j) {
        var on = i === j, k = mid(j), dx = Math.sin(k) * 12, dy = -Math.cos(k) * 12;
        sl.style.opacity = (i < 0 || on) ? '1' : '.38';
        sl.style.transform = on ? 'translate(' + dx.toFixed(1) + 'px,' + dy.toFixed(1) + 'px)' : '';
        sl.classList.toggle('on', on);
        /* the % label rides out with its slice and grows a little */
        var l = labs[j]; if (l) { var f = pie.getBoundingClientRect().width / 480;
          l.style.transform = l.dataset.t0 + (on ? ' translate(' + (dx * f * 1.6).toFixed(1) + 'px,' + (dy * f * 1.6).toFixed(1) + 'px) scale(1.12)' : '');
          l.style.opacity = (i < 0 || on) ? '1' : '.4'; }
      });
      keys.forEach(function (k, j) { k.classList.toggle('on', i === j); k.classList.toggle('dim', i >= 0 && i !== j); k.setAttribute('aria-expanded', i === j ? 'true' : 'false'); });
      /* keys open and close with a transition: keep the line on its key while they move */
      cancelAnimationFrame(drawT); var t0 = performance.now();
      (function tick(now) { draw(act); if (now - t0 < 450) drawT = requestAnimationFrame(tick); })(t0);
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
      l.tabIndex = 0; l.setAttribute('role', 'button');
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
  /* Follow the money: pick projected earnings and watch the money cascade down the levels.
     SAMPLE NUMBERS (placeholders until Nirvan confirms):
     costs off the top = distribution and sales fees (30% of every dollar) + ongoing costs such as accounting,
     legal, admin and marketing (an estimated 10% of every dollar) + one-time launch marketing (flat). */
  (function () {
    var fm = root.querySelector('.fm'); if (!fm) return;
    var DIST = 0.30, ONGOING = 0.10, LAUNCH = 300000, PAYBACK = 2900000, IMPACT_CAP = 2018750, SPLIT = [0.50, 0.26, 0.24];
    function costs(e) { return Math.min(e, e * (DIST + ONGOING) + LAUNCH); }
    var BE = Math.round((PAYBACK + LAUNCH) / (1 - DIST - ONGOING));               /* earnings where everyone is paid back */
    var PMAX = IMPACT_CAP / SPLIT[2];                                               /* profit that fills the impact pool */
    var CAPE = Math.round((PAYBACK + LAUNCH + PMAX) / (1 - DIST - ONGOING));      /* the slider stops here */
    /* slider: $50K steps up to break-even, $100K steps after it, ending exactly at the cap */
    var STEPS = [], v;
    for (v = 500000; v < BE; v += 50000) STEPS.push(v);
    STEPS.push(BE);
    for (v = Math.ceil(BE / 100000) * 100000; v < CAPE; v += 100000) if (v > BE) STEPS.push(v);
    STEPS.push(CAPE);
    function nearest(e) { var b = 0; for (var i = 1; i < STEPS.length; i++) if (Math.abs(STEPS[i] - e) < Math.abs(STEPS[b] - e)) b = i; return b; }
    var q = function (k) { return root.querySelector('[data-fm="' + k + '"]'); };
    var rows = [].slice.call(root.querySelectorAll('.fmr')), fills = rows.map(function (r) { return r.querySelector('.fmf'); });
    var ks = [].slice.call(root.querySelectorAll('.fmk')), kf = ks.map(function (k) { return k.querySelector('i'); });
    var bar = root.querySelector('.fmbar'), segs = [].slice.call(root.querySelectorAll('.fmbar i')), dsegs = [].slice.call(root.querySelectorAll('.fmdb i'));
    var sl = root.querySelector('.fmsl'), btn = root.querySelector('.fmplay'), card = root.querySelector('.fmcard');
    function money(n) { n = Math.max(0, n);
      if (n >= 1e6) return '$' + (Math.round(n / 1e4) / 100).toLocaleString('en-US', { maximumFractionDigits: 2 }) + 'M';
      if (n >= 1e3) return '$' + Math.round(n / 1e3).toLocaleString('en-US') + 'K'; return '$' + Math.round(n); }
    function split(P) { var imp = Math.min(P * SPLIT[2], IMPACT_CAP), rest = P - imp;
      return [rest * SPLIT[0] / (SPLIT[0] + SPLIT[1]), rest * SPLIT[1] / (SPLIT[0] + SPLIT[1]), imp]; }
    function parts(e) { var c = costs(e), pb = Math.min(Math.max(e - c, 0), PAYBACK); return { c: c, pb: pb, P: Math.max(e - c - pb, 0) }; }
    var beIdx = STEPS.indexOf(BE);
    card.style.setProperty('--be', beIdx / (STEPS.length - 1));
    sl.max = STEPS.length - 1; sl.value = nearest(8000000);
    q('be').textContent = 'Profit starts at ' + money(BE); q('max').textContent = money(CAPE);
    var E = STEPS[+sl.value], raf = 0;
    /* st: e = earnings being shown, f1 = first level fill, flow = money that has passed level 1, pipe = [0..1] x3 */
    function render(st) {
      var e = st.e, x = parts(e), flow = st.flow;
      var c = Math.min(flow, x.c), pb = Math.min(Math.max(flow - x.c, 0), x.pb), P = Math.max(flow - x.c - x.pb, 0);
      fills[0].style.width = (st.f1 * 100) + '%';
      fills[1].style.width = (x.c > 0 ? c / x.c * 100 : 0) + '%';
      fills[2].style.width = (pb / PAYBACK * 100) + '%';
      ks.forEach(function (k, j) { k.classList.toggle('show', st.pipe[j] > 0); k.classList.toggle('full', st.pipe[j] >= 1); kf[j].style.height = (st.pipe[j] * 20) + 'px'; });
      var sp = split(P);
      segs.forEach(function (g, j) { g.style.height = (sp[j] / PMAX * 100) + '%'; g.classList.toggle('sm', sp[j] / PMAX * bar.clientHeight < 18); });
      bar.style.setProperty('--fk', Math.max(0.08, 1 - P / PMAX)); rows[3].classList.toggle('fmhas', P > 1);
      q('a0').textContent = money(st.a0); q('a1').textContent = money(c); q('a2').textContent = money(pb);
      /* one running number: a loss (what is still unpaid) that shrinks and flips to profit past break-even */
      var net = flow - (e * (DIST + ONGOING) + LAUNCH) - PAYBACK, a3 = q('a3');
      a3.textContent = net < -1 ? '\u2212' + money(-net) + ' loss' : money(P) + ' profit';
      a3.classList.toggle('loss', net < -1); rows[3].classList.toggle('fmloss', net < -1);
      if (document.activeElement !== dial) dial.value = money(e);
      q('live').textContent = money(st.dial);
      q('r0').textContent = money(sp[0]); q('r1').textContent = money(sp[1]); q('r2').textContent = money(sp[2]);
      /* the readout follows the money as it comes in */
      var m = st.flow <= 0 ? '' : net < -1 ? 'A ' + money(-net) + ' loss, but the film got made and got out there. That was always the goal.'
        : sp[2] >= IMPACT_CAP - 500 ? 'Unbelievable! Every donated dollar paid forward ($' + (1615000).toLocaleString('en-US') + '), plus $' + (IMPACT_CAP - 1615000).toLocaleString('en-US') + ' more for impact.'
        : P <= 1 ? 'We broke even and paid back the crew for 13+ years of work. Most films never get here.'
        : 'We\u2019re earning, and a share funds more impact: ' + money(sp[2]) + '.';
      q('msg').textContent = m;
      /* where each dollar goes, as shares of what the film earns */
      var d = [e * DIST, e * ONGOING, Math.max(x.c - e * (DIST + ONGOING), 0), x.pb, x.P], tot = e || 1;
      dsegs.forEach(function (g, j) { g.style.width = (d[j] / tot * 100) + '%'; });
      ['d0', 'd1', 'd2', 'd3', 'd4'].forEach(function (k, j) { q(k).textContent = Math.round(d[j] / tot * 100) + '%'; });
    }
    function fullSt(e) { var x = parts(e); return { e: e, f1: 1, a0: e, dial: e, flow: e, done: 1, pipe: [1, x.pb > 0 ? 1 : 0, x.P > 0 ? 1 : 0] }; }
    var shownE = E, dial = q('dial');
    function glide(to) { /* slider: move smoothly from what is showing to the new amount, without replaying */
      cancelAnimationFrame(raf);
      var from = shownE, T0 = performance.now(), D = matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : 450;
      (function step(now) {
        var u = D ? Math.min(1, (now - T0) / D) : 1, k = 1 - Math.pow(1 - u, 3), e = from + (to - from) * k;
        shownE = e; render(fullSt(u >= 1 ? to : e));
        if (u < 1) raf = requestAnimationFrame(step); else shownE = to;
      })(T0);
    }
    function play() {
      cancelAnimationFrame(raf);
      if (matchMedia('(prefers-reduced-motion: reduce)').matches) { shownE = E; render(fullSt(E)); return; }
      /* zigzag: level 1 fills left to right, pours down its right-hand pipe into level 2 (right to left),
         down the left-hand pipe into level 3 (left to right), then down the right into profit */
      var x = parts(E), B1 = x.c, B2 = x.c + x.pb;
      /* the counter is the money that has flowed: it reads the costs when level 2 is full, break-even
         when level 3 is full, then climbs into profit and eases out to land on the target as the column finishes */
      var io = function (u) { return u < .5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2; }, out = function (u) { return 1 - Math.pow(1 - u, 3); };
      var ph = [
        { d: 300, e: io, f: function (u, s) { s.pipe[0] = u; } },
        { d: 1400, e: io, f: function (u, s) { s.flow = B1 * u; } }
      ];
      if (x.pb > 0) { ph.push({ d: 300, e: io, f: function (u, s) { s.pipe[1] = u; } }); ph.push({ d: 1500, e: io, f: function (u, s) { s.flow = B1 + (B2 - B1) * u; } }); }
      if (x.P > 0) { ph.push({ d: 300, e: io, f: function (u, s) { s.pipe[2] = u; } }); ph.push({ d: 2200, e: out, f: function (u, s) { s.flow = B2 + (E - B2) * u; } }); }
      var T0 = performance.now();
      (function step(now) {
        var t = now - T0, st = { e: E, f1: 0, a0: 0, dial: 0, flow: 0, pipe: [0, 0, 0] }, end = true;
        for (var i = 0; i < ph.length; i++) { var u = Math.min(1, Math.max(0, t / ph[i].d)); ph[i].f(ph[i].e(u), st); t -= ph[i].d; if (u < 1) { end = false; break; } }
        st.f1 = E ? st.flow / E : 0; st.a0 = st.flow; st.dial = st.flow;
        st.done = end; render(st); shownE = E;
        if (!end) raf = requestAnimationFrame(step);
      })(T0);
    }
    var pop = q('pop'), popT = 0;
    function cheer(v) {
      var t = v >= CAPE ? 'Huge success! We did it.'
        : v >= 12500000 ? 'Whoa, dreaming big! Let’s hope you’re right.'
        : v >= 8000000 ? 'Now we’re talking!'
        : v > BE ? 'Profit! Additional impact begins.'
        : v >= BE - 1 ? 'We did it! A small miracle.'
        : v >= 1000000 ? 'Paying back 13+ years of work.'
        : 'Most films don’t profit. Thanks to donors, it can still be free.';
      if (t === lastCheer && pop.classList.contains('on')) { clearTimeout(popT); popT = setTimeout(function () { pop.classList.remove('on'); }, 3200); return; }
      lastCheer = t; pop.textContent = t; pop.classList.add('on'); clearTimeout(popT); popT = setTimeout(function () { pop.classList.remove('on'); }, 3200);
    }
    var lastCheer = '';
    function setE(v, fromSlider) { if (Math.abs(v - BE) < 25000) v = BE; var old = E; E = Math.min(CAPE, Math.max(STEPS[0], v)); if (!fromSlider) sl.value = nearest(E); if (E === old && shownE === E) return; glide(E); cheer(E); }
    sl.addEventListener('input', function () { setE(STEPS[+sl.value], true); });
    /* the big number is also a box you can type in: "8m", "750k", "$2,500,000" or just "6" (millions) */
    function parse(t) {
      t = String(t).toLowerCase().replace(/[$,\s]/g, ''); var m = t.match(/^(\d*\.?\d+)(m|mil|million|k|thousand)?$/); if (!m) return NaN;
      var n = parseFloat(m[1]), u = m[2] || ''; return u[0] === 'm' ? n * 1e6 : (u === 'k' || u === 'thousand') ? n * 1e3 : n < 1000 ? n * 1e6 : n; }
    function commit() { var n = parse(dial.value); if (isNaN(n)) { dial.value = money(E); return; } setE(Math.round(n / 1000) * 1000); dial.value = money(E); }
    dial.addEventListener('focus', function () { dial.select(); });
    dial.addEventListener('change', commit);
    dial.addEventListener('keydown', function (e) {
      if (e.key === 'Enter') { e.preventDefault(); commit(); dial.select(); }
      else if (e.key === 'Escape') { dial.value = money(E); dial.blur(); } });
    dial.addEventListener('blur', function () { dial.value = money(E); });
    btn.addEventListener('click', play);
    fm.addEventListener('click', play);
    fm.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); play(); } });
    render(fullSt(E));
    /* the flowing shimmer only runs while the tool is on screen; it plays once on its own the first time */
    if ('IntersectionObserver' in window) {
      var first = true;
      new IntersectionObserver(function (es) { var on = es[0].isIntersecting; card.classList.toggle('fmrun', on); if (on && first && es[0].intersectionRatio >= 0.35) { first = false; play(); } }, { threshold: [0, 0.35] }).observe(card);
    }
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
