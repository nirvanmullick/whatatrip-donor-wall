#!/usr/bin/env python3
"""Build whatatrip-donor-wall/impact-page/impact-block.html from the design mockup (Main.dc.html).
Usage: build_impact.py MOCKUP OUT IMG_SHA"""
import os, re, sys

src, out, sha = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(src, encoding='utf-8').read()
IMG = 'https://cdn.jsdelivr.net/gh/nirvanmullick/whatatrip-donor-wall@%s/impact-page/img/' % sha
BLOBS = {
    '/_blob/1f4aaa7f198aa9c7a5f19ccc6c2b22cd': IMG + 'impact-hero-desert.webp',
    '/_blob/rickhero': IMG + 'impact-hero-rick.webp',
    '/_blob/ed73362c81913dec307a1b3c617ba72f': IMG + 'impact-rick-face.webp',
    '/_blob/5983b27dafe378e30983894be22abca6': IMG + 'impact-arcturus.webp',
    '/_blob/a734f2f47de4c8b6e28e4d1d91b97a74': IMG + 'truthnotdare-logo-1000.webp',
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
#wat-imp section[id],#wat-imp #numbers,#wat-imp .piecard{scroll-margin-top:calc(var(--wat-hh,60px) + 64px)}
#wat-imp .mhx{display:grid;grid-template-columns:auto minmax(0,1fr);gap:24px 48px;align-items:center}
#wat-imp .mhr{min-width:0;display:flex;flex-direction:column;align-items:flex-start;gap:16px}
#wat-imp .mhg{display:flex;flex-direction:column;align-items:center;gap:16px}#wat-imp .mhg .ydon{margin-top:0}
@media(max-width:1100px){#wat-imp .mhx{grid-template-columns:minmax(0,1fr)}}
@media(max-width:820px){#wat-imp .mhx h3{font-size:48px!important}}
#wat-imp .bbar>div{min-width:132px!important;box-sizing:border-box}#wat-imp .bbar>div[hidden]{display:none}
@media(max-width:700px){#wat-imp .bbar{flex-direction:column}#wat-imp .bbar>div{flex:none!important;width:100%!important;min-width:0!important}}
#wat-imp #campaign-intro{scroll-margin-top:calc(var(--wat-hh,60px) + 84px)}
#wat-imp .gift2{flex:none;overflow:visible}
@media(max-width:820px){#wat-imp .mhead{grid-template-columns:minmax(0,1fr)!important;padding:28px!important;gap:16px!important}#wat-imp .gift2{justify-self:center;width:160px;height:auto}}
@media(max-width:820px){#wat-imp .mhead{display:flex!important;flex-direction:column}#wat-imp .mhg{display:contents}#wat-imp .mhg .gift2{order:0;align-self:center}#wat-imp .mhead>div:not(.mhg){order:1}#wat-imp .mhg .ydon{order:2;align-self:flex-start}}
#wat-imp .fmw{display:grid;grid-template-columns:minmax(0,2fr) minmax(240px,1fr);gap:40px;margin-top:24px;align-items:start}
#wat-imp .fm{display:grid;cursor:pointer;border-radius:10px}
#wat-imp .fm>.fmr,#wat-imp .fm>.fmk{display:none!important}
#wat-imp .fmsvg{display:block;width:100%;height:auto;font-family:inherit;max-width:820px}
#wat-imp .fmsvg text{font-family:inherit}
#wat-imp .fm{position:relative}#wat-imp .fmhs{position:absolute;background:none;border:0;padding:0;margin:0;cursor:pointer;border-radius:8px;-webkit-tap-highlight-color:transparent}#wat-imp .fmhs:focus-visible{outline:2px solid #6152a0;outline-offset:2px}
#wat-imp .fmtip{position:absolute;z-index:5;width:220px;padding:10px 12px;border-radius:8px;background:#1b1526;color:#f6f3fc;font-size:14px;line-height:1.4;box-shadow:0 8px 24px rgba(27,21,38,.18);border:0;opacity:0;pointer-events:none;transition:opacity .2s}#wat-imp .fmtip.on{opacity:1}
#wat-imp .fmmini{position:absolute;z-index:4;height:12px;margin:0;padding:0;background:none;-webkit-appearance:none;appearance:none;opacity:0;pointer-events:none;transition:opacity .2s;cursor:pointer}#wat-imp .fmmini::-webkit-slider-runnable-track{height:2px;border-radius:2px;background:rgba(97,82,160,.35)}#wat-imp .fmmini::-moz-range-track{height:2px;border-radius:2px;background:rgba(97,82,160,.35)}#wat-imp .fmmini::-webkit-slider-thumb{-webkit-appearance:none;appearance:none;width:10px;height:10px;margin-top:-4px;border-radius:50%;background:#6152a0;border:2px solid #fff;box-shadow:0 0 0 1px rgba(97,82,160,.4)}#wat-imp .fmmini::-moz-range-thumb{width:8px;height:8px;border-radius:50%;background:#6152a0;border:2px solid #fff}#wat-imp .fmmini.on{opacity:1;pointer-events:auto}
@media(prefers-reduced-motion:reduce){#wat-imp .fmmini{transition:none}}
@media(prefers-reduced-motion:reduce){#wat-imp .fmtip{transition:none}}
#wat-imp .fm:focus-visible{outline:2px solid #6152a0;outline-offset:6px}
#wat-imp .fmr{position:relative;overflow:hidden;background:#f3f0fa;border:1px solid #d9d3ec;border-radius:8px;color:#1b1526;font-size:16px}
#wat-imp .fmf{position:absolute;left:0;top:0;bottom:0;width:0;background:linear-gradient(90deg,#d9d1ee,#c3b8e6)}
#wat-imp .fmt{position:relative;display:flex;justify-content:space-between;align-items:center;gap:12px;padding:12px 14px;min-height:48px}
#wat-imp .fmt span{min-width:0}
#wat-imp .fma{flex:none;font-variant-numeric:tabular-nums;color:#3a3245}
#wat-imp .fmd{background:#1b1526;border-color:#1b1526;color:#fff}
#wat-imp .fmd b{color:#f1d28a}
#wat-imp .fmd .fma{color:#fff}
#wat-imp .fmk{position:relative;height:30px;margin:-1px 0;z-index:1}
#wat-imp .fmk::before{content:"";position:absolute;top:calc(-1 * var(--up,0px));bottom:0;left:var(--kx);width:16px;margin-left:-8px;background:#ebe8f0;border:1px solid #d9d3ec;border-bottom:0;border-radius:6px 6px 0 0;transition:background .3s}
#wat-imp .fmk.show::before{background:#f3f0fa}
#wat-imp .fmk i{position:absolute;top:0;left:var(--kx);width:14px;margin-left:-7px;height:0;overflow:hidden;background:linear-gradient(180deg,#d9d1ee,#b8acdf);-webkit-mask-image:linear-gradient(180deg,#000 calc(100% - 10px),transparent);mask-image:linear-gradient(180deg,#000 calc(100% - 10px),transparent)}
#wat-imp .fmk::after{content:"";position:absolute;z-index:1;top:8px;left:var(--kx);width:7px;height:7px;margin-left:-4.5px;border-right:2px solid #b9b4c4;border-bottom:2px solid #b9b4c4;transform:rotate(45deg);transition:border-color .3s}
#wat-imp .fmk.flow::after{border-color:#fff}
#wat-imp .fmk1::before{border-top:0;border-radius:0}#wat-imp .fmk1:not(.open) i{display:none}#wat-imp .fmk1:not(.open)::before{background:#ebe8f0}#wat-imp .fmk1:not(.open)::after{border-color:#b9b4c4}
#wat-imp .fmk.flow::after{animation:fmpulse 1s ease-in-out infinite}
#wat-imp .fmf::after{content:"";position:absolute;top:0;bottom:0;left:0;width:45%;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.2),rgba(255,255,255,0));transform:translateX(-100%);opacity:0}
#wat-imp .fmrun .fmf::after{opacity:1;animation:fmwave 5.5s ease-in-out infinite}
#wat-imp .fmrun .fm3 .fmf::after{animation-direction:reverse}
#wat-imp .fmstk{display:flex;flex-direction:column-reverse;padding:4px 14px 16px}
#wat-imp .fmrw{display:grid;grid-template-columns:minmax(0,1fr) 112px 26px;column-gap:12px;align-items:stretch;min-height:40px;transition:min-height .45s cubic-bezier(.3,.7,.3,1)}
#wat-imp .fmlb{display:flex;flex-direction:column;justify-content:center;align-items:flex-end;text-align:right;min-width:0;padding:4px 0}
#wat-imp .fmlb span{font-size:13px;line-height:1.25;color:#d9d3ea}
#wat-imp .fmlb em{font-style:normal;font-size:12px;color:#a9a1c4}
#wat-imp .fmbd{display:flex;align-items:center;justify-content:center;min-width:0;box-shadow:inset 0 -1px 0 rgba(255,255,255,.5)}
#wat-imp .fs0 .fmbd{background:#8796ca}#wat-imp .fs1 .fmbd{background:#33697f}#wat-imp .fs2 .fmbd{background:#9c8fd6;border-radius:4px 4px 0 0}#wat-imp .fs3 .fmbd{background:#6b6478;border-radius:0 0 4px 4px;box-shadow:none}
#wat-imp .fmbd b{font-size:15px;color:#fff;font-variant-numeric:tabular-nums;white-space:nowrap}
#wat-imp .fmimp .fmlb span{color:#f1d28a}
#wat-imp .fm4 > .fmt{padding-right:46px}
#wat-imp .fmpp{position:absolute;z-index:1;top:0;right:14px;bottom:27px;width:16px;background:#2f2840;border-radius:0 0 8px 0;overflow:hidden}
#wat-imp .fmpp i{position:absolute;left:0;right:0;top:0;height:0;background:#a497d8;transition:height .7s cubic-bezier(.4,0,.2,1)}
#wat-imp .fmpp.on i{height:100%}
#wat-imp .fmst{position:relative;align-self:center;height:12px;margin:0 4px 0 -12px;background:#2f2840;overflow:hidden}
#wat-imp .fmst::after{content:"";position:absolute;top:0;bottom:0;right:0;width:0;background:#a497d8;transition:width .35s ease-out}
#wat-imp .fmst.on::after{width:100%}
#wat-imp .fs0 .fmst::after{background:linear-gradient(90deg,#8796ca,#a497d8 85%)}#wat-imp .fs1 .fmst::after{background:linear-gradient(90deg,#33697f,#a497d8 85%)}#wat-imp .fs2 .fmst::after{background:linear-gradient(90deg,#9c8fd6,#a497d8 85%)}#wat-imp .fs3 .fmst::after{background:linear-gradient(90deg,#6b6478,#a497d8 85%)}
#wat-imp .fs2 .fmst::after{transition-delay:.15s}#wat-imp .fs1 .fmst::after{transition-delay:.3s}#wat-imp .fs0 .fmst::after{transition-delay:.45s}#wat-imp .fs3 .fmst::after{transition-delay:.6s}
#wat-imp .fmpp.flow i{background-image:linear-gradient(180deg,rgba(255,255,255,0) 30%,rgba(255,255,255,.28) 50%,rgba(255,255,255,0) 70%),linear-gradient(180deg,#a497d8,#a497d8);background-size:100% 240%,100% 100%;animation:fmpipe 1.4s linear infinite}
@keyframes fmpipe{from{background-position:0 100%,0 0}to{background-position:0 -140%,0 0}}
@media(prefers-reduced-motion:reduce){#wat-imp .fmpp.flow i{animation:none}}
#wat-imp .fs3 .fmlb{padding:0}
#wat-imp .fmrun .fmbd{background-image:linear-gradient(0deg,rgba(255,255,255,0) 30%,rgba(255,255,255,.1) 50%,rgba(255,255,255,0) 70%);background-size:100% 220%;animation:fmshine 5.5s ease-in-out infinite}
@media(max-width:600px){#wat-imp .fmrw{grid-template-columns:minmax(0,1fr) 92px 26px}}
@keyframes fmwave{to{transform:translateX(230%)}}
@keyframes fmpulse{50%{opacity:.35;transform:translateY(3px) rotate(45deg)}}
@keyframes fmshine{from{background-position:0 120%}to{background-position:0 -120%}}
@media(prefers-reduced-motion:reduce){#wat-imp .fmrun .fmf::after,#wat-imp .fmk.flow::after,#wat-imp .fmrun .fmbd{animation:none}}
#wat-imp .fmdol{margin-top:4px}
#wat-imp .fmdl{font-size:13px;font-weight:700;color:#5b6478;margin-bottom:6px}
#wat-imp .fmdb{display:flex;height:12px;border-radius:3px;overflow:hidden;background:#f3f0fa}
#wat-imp .fmdb i{display:block;height:100%;width:0;transition:width .5s cubic-bezier(.3,.7,.3,1)}
#wat-imp .fmdb i:nth-child(1),#wat-imp .fmdk span:nth-child(1) i{background:#c3b8e6}
#wat-imp .fmdb i:nth-child(2),#wat-imp .fmdk span:nth-child(2) i{background:#6b6478}
#wat-imp .fmdb i:nth-child(3),#wat-imp .fmdk span:nth-child(3) i{background:#1b1526}
#wat-imp .fmdk{display:flex;flex-wrap:wrap;gap:4px 14px;margin-top:8px;font-size:12px;color:#4a4160}
#wat-imp .fmdk span{display:inline-flex;align-items:center;gap:5px;white-space:nowrap}
#wat-imp .fmdk i{display:inline-block;width:9px;height:9px;border-radius:2px}
#wat-imp .fmdk b{font-variant-numeric:tabular-nums}
#wat-imp .fm2 .fmf,#wat-imp .fm3 .fmf,#wat-imp .fm35 .fmf{top:auto;left:0;right:0;width:auto;height:0;background:linear-gradient(0deg,#c3b8e6,#d9d1ee)}
#wat-imp .fm2 .fmf::after,#wat-imp .fm3 .fmf::after,#wat-imp .fm35 .fmf::after{display:none}
#wat-imp .fm1{margin:0}#wat-imp .fmk1{--kx:64px}#wat-imp .fm2{margin:0 18% 0 6%}#wat-imp .fm3{margin:0 7% 0 12%}#wat-imp .fm35{margin:0 32px 0 6%}#wat-imp .fm4{margin:0 0 0 auto;width:min(100%,400px)}

#wat-imp .fmside{display:flex;flex-direction:column;gap:10px;min-width:0}
#wat-imp .fmdial{font-size:64px;line-height:1;color:#6152a0;font-variant-numeric:tabular-nums}
#wat-imp .fmsl{width:100%;accent-color:#6152a0;height:32px;margin:0;-webkit-appearance:none;appearance:none;background:none;touch-action:pan-y;cursor:pointer}#wat-imp .fmsl::-webkit-slider-runnable-track{height:6px;border-radius:3px;background:linear-gradient(to right,#6152a0 var(--fp,0px),#d9d3ec var(--fp,0px))}#wat-imp .fmsl::-moz-range-track{height:6px;border-radius:3px;background:#d9d3ec}#wat-imp .fmsl::-webkit-slider-thumb{-webkit-appearance:none;appearance:none;width:18px;height:18px;margin-top:-6px;border:0;border-radius:50%;background:#6152a0;box-shadow:0 0 0 2px #fff,0 1px 4px rgba(27,21,38,.35)}#wat-imp .fmsl::-moz-range-thumb{width:18px;height:18px;border:0;border-radius:50%;background:#6152a0;box-shadow:0 0 0 2px #fff,0 1px 4px rgba(27,21,38,.35)}#wat-imp .fmsl::-moz-range-progress{height:6px;border-radius:3px;background:#6152a0}#wat-imp .fmsl:focus-visible{outline:2px solid #6152a0;outline-offset:4px}
#wat-imp .ydon{display:inline-flex}
#wat-imp .ydon{display:inline-flex;align-items:center;justify-content:center;min-height:48px;min-width:160px;margin-top:24px;padding:0 28px;border-radius:999px;background:#f1d28a;color:#1b1526;font-weight:700;font-size:17px;text-decoration:none;box-shadow:0 2px 10px rgba(27,21,38,.18)}#wat-imp .ydon:hover{background:#f6dea3}#wat-imp .ydon:focus-visible{outline:2px solid #fff;outline-offset:3px}html.wat-jopen main.container,html.wat-jopen .fe-block:has(#wat-imp){z-index:2147483000!important}#wat-imp .jdlg{position:fixed;inset:0;z-index:2147483000;display:flex;align-items:center;justify-content:center;padding:max(16px,env(safe-area-inset-top)) 16px 16px;background:rgba(5,4,8,.72)}#wat-imp .jdlg[hidden]{display:none}#wat-imp .jcard{position:relative;font-family:'IBM Plex Sans',system-ui,sans-serif;width:min(560px,100%);max-height:calc(100vh - 32px);max-height:calc(100dvh - 32px);overflow:auto;overscroll-behavior:contain;box-sizing:border-box;background:#fff;color:#1d2430;border-radius:16px;padding:36px 32px 28px;box-shadow:0 20px 60px rgba(0,0,0,.5);text-align:left}#wat-imp .jcard *{box-sizing:border-box}#wat-imp .jcard [hidden]{display:none!important}#wat-imp .jcard h3{margin:0 0 6px;font-size:26px;line-height:1.2;color:#0b0909;font-family:inherit;text-transform:none;letter-spacing:0;text-wrap:balance}#wat-imp .jcheck{color:#2f9bff}#wat-imp .jsub{margin:0 0 20px;font-size:15.5px;color:#4a5563}#wat-imp .jmute{color:#7a8592;font-weight:400;letter-spacing:.02em;text-transform:none}#wat-imp .jx{position:absolute;top:8px;right:8px;width:44px;height:44px;border:0;background:none;color:#6b7480;font-size:28px;cursor:pointer;border-radius:8px}#wat-imp .jx:hover{color:#0b0909}#wat-imp .jx:focus-visible{outline:2px solid #2f9bff}#wat-imp .jf{display:grid;gap:8px;margin:0 0 18px}#wat-imp .jf>span,#wat-imp .jroles legend{font:500 12.5px/1.2 'IBM Plex Mono',ui-monospace,monospace;letter-spacing:.12em;text-transform:uppercase;color:#1f6fd1}#wat-imp .jcard input[type=text],#wat-imp .jcard input[type=email],#wat-imp .jcard input[type=tel],#wat-imp .jcard textarea{display:block;width:100%;min-width:0;margin:0;padding:13px 14px;border:2px solid transparent;border-radius:12px;background:linear-gradient(#f5f9ff,#f5f9ff) padding-box,linear-gradient(90deg,#2f9bff,#a46ef2 55%,#e5311f) border-box;color:#0b0909;font:400 16px/1.3 'IBM Plex Sans',system-ui,sans-serif}#wat-imp .jcard input:focus,#wat-imp .jcard textarea:focus{outline:none;background:linear-gradient(#fff,#fff) padding-box,linear-gradient(90deg,#2f9bff,#a46ef2 55%,#e5311f) border-box;box-shadow:0 0 0 4px rgba(47,155,255,.18)}#wat-imp .jcard ::placeholder{color:#6d7b8c}#wat-imp .jcount{text-align:right;font-size:12px;color:#7a8592}#wat-imp .jroles{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px 14px;margin:0 0 20px;padding:0;border:0;min-width:0}#wat-imp .jroles legend{grid-column:1/-1;padding:0;margin:0 0 12px}#wat-imp .jroles label,#wat-imp .jsms{display:flex;align-items:center;gap:10px;margin:0;font-size:15px;line-height:1.3;color:#1d2430;cursor:pointer;min-height:28px}#wat-imp .jroles input,#wat-imp .jsms input{appearance:none;-webkit-appearance:none;width:20px;height:20px;margin:0;flex:none;border:2px solid transparent;border-radius:6px;cursor:pointer;display:grid;place-items:center;background:linear-gradient(#fff,#fff) padding-box,linear-gradient(135deg,#2f9bff,#a46ef2 55%,#e5311f) border-box}#wat-imp .jroles input:checked,#wat-imp .jsms input:checked{background:linear-gradient(135deg,#2f9bff,#a46ef2 55%,#e5311f) border-box}#wat-imp .jroles input:checked::after,#wat-imp .jsms input:checked::after{content:'\\2713';color:#fff;font-size:13px;font-weight:700;line-height:1}#wat-imp .jroles input:checked+span{color:#1f6fd1;font-weight:600}#wat-imp .jroles input:focus-visible,#wat-imp .jsms input:focus-visible{outline:2px solid #2f9bff;outline-offset:2px}#wat-imp .jcontact{border-top:1px solid #e6ebf1;padding-top:20px;gap:12px}#wat-imp .jsms{font-size:13px;color:#4a5563}#wat-imp .jaddbtn{display:flex;align-items:center;gap:10px;width:100%;min-height:48px;padding:13px 14px;border:2px dashed #b9c7d8;border-radius:12px;background:#fafcff;color:#1f6fd1;font:500 16px/1.2 'IBM Plex Sans',system-ui,sans-serif;text-align:left;cursor:pointer}#wat-imp .jaddbtn:hover{border-color:#2f9bff;background:#f2f8ff}#wat-imp .jplus{display:inline-grid;place-items:center;width:22px;height:22px;border-radius:50%;background:linear-gradient(135deg,#2f9bff,#e5311f);color:#fff;font-weight:600}#wat-imp .jaddr{display:grid;gap:12px}#wat-imp .jrow{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:12px}#wat-imp .jig{position:relative;display:block}#wat-imp .jat{position:absolute;left:16px;top:50%;transform:translateY(-50%);color:#6d7b8c;font-weight:500;pointer-events:none}#wat-imp .jcard .jig input{padding-left:34px}#wat-imp .jact{display:flex;flex-direction:column;gap:8px;align-items:stretch;margin-top:6px}#wat-imp .jgo{min-height:52px;padding:0 28px;border:0;border-radius:12px;background:linear-gradient(90deg,#2f9bff 0%,#a46ef2 25%,#e5311f 50%,#a46ef2 75%,#2f9bff 100%) 0 0/200% 100%;color:#fff;text-shadow:0 1px 2px rgba(0,0,0,.35);font:600 16px/1 'IBM Plex Sans',system-ui,sans-serif;letter-spacing:.04em;text-transform:uppercase;cursor:pointer}#wat-imp .jgo[disabled]{opacity:.6;cursor:default}#wat-imp .jgo:focus-visible{outline:2px solid #1f6fd1;outline-offset:3px}#wat-imp .jskip{min-height:44px;border:0;background:none;color:#4a5563;font:500 15px 'IBM Plex Sans',system-ui,sans-serif;text-decoration:underline;cursor:pointer}#wat-imp .jfollow{display:grid;gap:10px;margin:0 0 16px}#wat-imp .jbtn{display:flex;align-items:center;justify-content:center;gap:10px;min-height:48px;border-radius:12px;border:1px solid #d3dbe5;color:#1d2430;text-decoration:none;font-weight:600}#wat-imp .jbtn:hover{border-color:#2f9bff}#wat-imp .jshare{text-align:center}#wat-imp .jsharebtn{min-height:44px;border:0;background:none;color:#1f6fd1;font:600 15px 'IBM Plex Sans',system-ui,sans-serif;cursor:pointer}#wat-imp .jopts{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin:8px 0 0}#wat-imp .jopts a,#wat-imp .jopts button{display:inline-flex;align-items:center;min-height:40px;padding:0 14px;border:1px solid #d3dbe5;border-radius:999px;background:#fff;color:#1d2430;font:500 14px 'IBM Plex Sans',system-ui,sans-serif;text-decoration:none;cursor:pointer}#wat-imp .jclose{text-align:center;margin:12px 0 0}#wat-imp .jmsg{min-height:20px;margin:10px 0 0;font-size:14.5px;color:#b4261a}#wat-imp .jhp{position:absolute;left:-9999px}@media(max-width:480px){#wat-imp .jcard{padding:32px 20px 22px}#wat-imp .jroles label{font-size:14px;align-items:flex-start}#wat-imp .jrow{grid-template-columns:minmax(0,1fr)}}
@media(max-width:600px){#wat-imp .bcols{grid-template-columns:1fr!important}}
#wat-imp .fmticks{position:absolute;left:0;right:0;top:calc(100% + 2px);z-index:1;display:flex;justify-content:space-between;font-size:12px;line-height:1;color:#5b6478;pointer-events:none;opacity:0;transition:opacity .2s}#wat-imp .fmtrack:hover .fmticks,#wat-imp .fmtrack:focus-within .fmticks{opacity:1} /* the ends of the range sit right on the track and show only while you use it (Nirvan) */
#wat-imp .fmplay{align-self:flex-start;min-height:44px;padding:0 22px;border:0;border-radius:999px;background:#6152a0;color:#fff;font:700 16px/1 inherit;font-family:inherit;cursor:pointer}
#wat-imp .fmplay:hover{background:#544594}
#wat-imp .fmplay:focus-visible{outline:2px solid #1b1526;outline-offset:3px}
#wat-imp .fmmsg{margin:4px 0 0;font-size:14px;color:#3a3245;min-height:2.6em;transition:opacity .6s ease}
#wat-imp .fmmsg.hold{opacity:0;transition:none}
@media (prefers-reduced-motion:reduce){#wat-imp .fmmsg{transition:none}}
#wat-imp .fmnote{margin:0;font-size:12px;color:#5b6478}
#wat-imp .fmvars{display:block;width:100%;margin:4px 0 16px}#wat-imp .fmvars[hidden]{display:none}#wat-imp .fmvars>.fmvh{display:flex}#wat-imp .fmgear{flex:none;color:#6152a0}#wat-imp .fmvh span{flex:1;text-align:left}
#wat-imp .fmvh{display:inline-flex;min-height:44px;align-items:center;gap:8px;padding:0 4px;margin:0;border:0;background:none;font:inherit;font-size:14px;font-weight:600;color:#5b6478;cursor:pointer;text-align:left}#wat-imp .fmvh:hover{color:#6152a0}#wat-imp .fmvh[aria-expanded="true"] .fmgear{transform:rotate(60deg)}#wat-imp .fmgear{transition:transform .3s}
#wat-imp .fmvh:focus-visible{outline:2px solid #6152a0;outline-offset:-2px;border-radius:8px}
#wat-imp .fmvh i{flex:none;width:9px;height:9px;margin-top:-4px;border-right:2px solid #6152a0;border-bottom:2px solid #6152a0;transform:rotate(45deg);transition:transform .25s}
#wat-imp .fmvh[aria-expanded="true"] i{transform:rotate(-135deg);margin-top:4px}
#wat-imp .fmvb{margin-top:8px;padding:16px;border:1px solid #d9d3ec;border-radius:8px;background:#f6f3fc}
#wat-imp .fmvr{display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:baseline;gap:0 12px;padding:10px 0 4px;border-top:1px solid #ece7f7;font-size:14px;color:#3a3245}
#wat-imp .fmvr label{min-width:0}
#wat-imp .fmlk{display:flex;align-items:center;gap:12px;padding:10px 0 4px;border-top:1px solid #ece7f7}
#wat-imp .fmlink{display:inline-flex;align-items:center;gap:6px;min-height:44px;padding:0 12px;border:1px solid #cfc8e6;border-radius:999px;background:#f6f3fc;color:#6152a0;font:inherit;font-size:14px;font-weight:600;cursor:pointer;flex:none}
#wat-imp .fmlink[aria-pressed=false]{background:#fff;color:#5b6478}
#wat-imp .fmlink .fmlx{display:none}
#wat-imp .fmlink[aria-pressed=false] .fmlx{display:inline}
#wat-imp .fmlink:focus-visible{outline:2px solid #6152a0;outline-offset:2px}
#wat-imp .fmlk small{min-width:0;font-size:13px;line-height:1.4;color:#5b6478}
#wat-imp .fmvr b{color:#6152a0;font-variant-numeric:tabular-nums}
#wat-imp .fmvsl{grid-column:1 / -1;width:100%;height:32px;margin:0;accent-color:#6152a0;cursor:pointer}
@media(prefers-reduced-motion:reduce){#wat-imp .fmvh i{transition:none}}
#wat-imp .fmvs{margin:8px 0 0;font-size:12px;color:#5b6478}#wat-imp .fmreset{display:inline-flex;align-items:center;min-height:44px;margin:4px 0 0;padding:0;background:none;border:0;color:#6152a0;font:inherit;font-size:14px;font-weight:600;text-decoration:underline;text-underline-offset:3px;cursor:pointer}#wat-imp .fmreset:focus-visible{outline:2px solid #6152a0;outline-offset:2px;border-radius:4px}
@media(max-width:820px){#wat-imp .fmw{grid-template-columns:minmax(0,1fr);gap:24px}#wat-imp .fmcard{padding:24px!important}
#wat-imp .fm1{margin:0}#wat-imp .fmk1{--kx:52px}#wat-imp .fmtk{width:104px;height:104px}#wat-imp .fm2{margin:0 14% 0 4%}#wat-imp .fm3{margin:0 4% 0 12%}#wat-imp .fm35{margin:0 32px 0 4%}#wat-imp .fm4{margin:0 0 0 auto;width:min(100%,360px)}
#wat-imp .fmdial{font-size:52px}#wat-imp .fmside{order:-1}#wat-imp .fmt{font-size:15px}}
#wat-imp .fmdw{position:relative}
#wat-imp .fmlive{display:flex;align-items:center;flex-wrap:wrap;gap:12px 20px;position:absolute;left:62%;top:8%;transform:translateY(-50%);z-index:2}
#wat-imp .fmlv{display:flex;flex-direction:column;min-width:0}
#wat-imp .fmlv span{font-size:13px;color:#5b6478}
#wat-imp .fmlv b{font-size:28px;line-height:1.1;color:#1b1526;font-variant-numeric:tabular-nums}
#wat-imp .fmmk{display:flex;align-items:baseline;flex-wrap:wrap;gap:4px 10px;font-size:13px;color:#5b6478}
#wat-imp .fmmk input{width:96px;min-width:0;box-sizing:border-box;padding:2px 0;margin:0;border:0;border-bottom:1px dashed #cfc8e6;border-radius:0;background:transparent;font:inherit;font-size:16px;font-weight:700;color:#6152a0;font-variant-numeric:tabular-nums}
#wat-imp .fmmk input:hover{border-bottom-color:#6152a0}
#wat-imp .fmmk input:focus{outline:2px solid #6152a0;outline-offset:3px}
#wat-imp .fmr.fmtank{display:flex;align-items:flex-end;justify-content:flex-start;gap:16px;background:none;border:0;border-radius:0;overflow:visible}
#wat-imp .fmtl{display:flex;flex-direction:column;align-items:flex-start;text-align:left;min-width:0;padding-bottom:6px}
#wat-imp .fmtl b{font-size:17px;color:#1b1526}
#wat-imp .fmtl span{font-size:15px;line-height:1.35;color:#3a3245}
#wat-imp .fmtk{position:relative;flex:none;width:128px;height:128px;border:1px solid #cfc8e6;border-radius:6px;background:#f6f3fc;overflow:hidden}
#wat-imp .fmtk .fmf{top:auto;right:0;bottom:0;width:auto;height:0;background:linear-gradient(0deg,#c3b8e6,#d9d1ee)}
#wat-imp .fmtk .fmf::after{display:none}
#wat-imp .fmtk .fma{position:relative;z-index:1;display:flex;flex-direction:column;align-items:center;justify-content:center;height:100%;font-size:19px;line-height:1.15;color:#1b1526;text-align:center}
#wat-imp .fmtk .fma small{font-size:12px;font-weight:600;color:#3a3245}
#wat-imp .fmin{width:3.7em;min-width:0;box-sizing:border-box;padding:0 2px;margin:0;border:0;border-bottom:1px dashed #6152a0;border-radius:0;background:transparent;font:inherit;font-weight:700;color:#6152a0;font-variant-numeric:tabular-nums}
#wat-imp .fmin:hover{background:rgba(255,255,255,.5)}
#wat-imp .fmin:focus{outline:2px solid #6152a0;outline-offset:2px}
#wat-imp .fmif{display:block;font-size:14px;color:#5b6478;margin:2px 0 4px}
#wat-imp input.fmdial{display:block;width:100%;min-width:0;box-sizing:border-box;padding:0 0 2px;margin:0;border:0;border-bottom:1px dashed #cfc8e6;border-radius:0;background:transparent;color:#6152a0;cursor:text;transition:border-color .2s}
#wat-imp input.fmdial:hover{border-bottom-color:#6152a0}
#wat-imp input.fmdial:focus{outline:2px solid #6152a0;outline-offset:3px;border-bottom-color:transparent}
#wat-imp .fmd .fma.loss{color:#d9d1ee;opacity:1}
#wat-imp .fmpop{position:relative;display:inline-block;max-width:100%;margin:0 0 12px;padding:8px 14px;border-radius:12px;background:#6152a0;color:#fff;font-size:15px;font-weight:600;line-height:1.3;opacity:0;transform:translateY(6px) scale(.96);transform-origin:left bottom;transition:opacity .25s,transform .25s;pointer-events:none}
#wat-imp .fmdw{min-height:calc(64px + 60px)}#wat-imp .fmdrow{display:flex;align-items:flex-end;gap:12px;min-width:0}#wat-imp .fmdrow input.fmdial{flex:0 1 auto;width:auto}#wat-imp .fmdl{flex:none;margin:0 0 8px;font:700 15px/1.15 Anton,Impact,sans-serif;letter-spacing:.03em;text-transform:uppercase;color:#6152a0;cursor:text}
#wat-imp .fmpop::after{content:"";position:absolute;left:22px;top:100%;border:7px solid transparent;border-top-color:#6152a0}
#wat-imp .fmpop.on{opacity:1;transform:none}
#wat-imp .fmd .fma{font-weight:700}
#wat-imp .fmtrack{position:relative}
#wat-imp .fmbe{position:absolute;top:2px;bottom:2px;left:calc(9px + (100% - 18px) * var(--be,.4));width:2px;margin-left:-1px;background:#1b1526;border-radius:1px;pointer-events:none}
#wat-imp .fmzones{position:relative;height:20px;margin:16px 0 2px;font-size:12px;font-weight:600;line-height:1.3;white-space:nowrap}#wat-imp .fmzc,#wat-imp .fmzp{position:absolute;top:0}#wat-imp .fmzc{right:calc(100% - 9px - (100% - 18px) * var(--be,.4));padding-right:10px;color:#5b6478}#wat-imp .fmzp{left:calc(9px + (100% - 18px) * var(--be,.4));padding-left:10px;color:#6152a0}#wat-imp .fmzones::after{content:'';position:absolute;top:2px;bottom:-6px;left:calc(9px + (100% - 18px) * var(--be,.4));width:2px;margin-left:-1px;background:#1b1526;border-radius:1px}#wat-imp .fmbez{position:relative;height:36px;margin-top:-2px;font-size:12px;line-height:1.3;color:#5b6478}#wat-imp .fmrep{margin:20px 0 16px;padding:20px;border:1px solid #d9d3ec;border-radius:8px;background:#fff}#wat-imp .fmrep .fmlos h4{color:#b3261e}
#wat-imp .fmrep .fmpl.loss,#wat-imp .fmrep .fmpl.loss b{color:#b3261e}#wat-imp .fmlos th small{display:block;font-weight:400;font-size:12px;color:#5b6478}#wat-imp .fmrep .fmlos td,#wat-imp .fmrep .fmlos tfoot td{color:#b3261e;font-weight:700}#wat-imp .fmlos[hidden]{display:none}@media(max-width:600px){#wat-imp .piecard{gap:0!important}#wat-imp .pietx{display:contents}#wat-imp .piecard .piehd{order:-1}#wat-imp .piecard>div:first-child{margin:8px 0 24px}#wat-imp #numbers{padding:0 8px}#wat-imp .fmcard{padding:20px 10px!important}#wat-imp .fmcard>p,#wat-imp .fmcard>h3{padding:0 8px}#wat-imp .fmw{position:relative;margin-top:12px}#wat-imp .fmside{order:0!important}#wat-imp .fmrep{display:none!important}#wat-imp .fmplay{box-shadow:0 2px 8px rgba(27,21,38,.25)}#wat-imp .fmsvg{max-height:calc(100svh - 150px);margin:0 auto}}
#wat-imp .bdpie{margin:8px 0 24px;padding-top:24px;border-top:1px solid #ebe7f5}#wat-imp .bdh{margin:0 0 16px;font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#6152a0}#wat-imp .bdg{display:grid;grid-template-columns:minmax(0,280px) minmax(0,1fr);gap:48px;align-items:start}#wat-imp .bdfig{margin:0}#wat-imp .bdfig svg{display:block;width:100%;height:auto}#wat-imp .bdpie{position:relative}#wat-imp .bdl{display:grid;gap:6px;min-width:0}#wat-imp .bdrow{display:grid;grid-template-columns:14px minmax(0,1fr) auto 16px;gap:12px;align-items:center;width:100%;min-height:44px;padding:8px 10px;border:1px solid transparent;border-radius:8px;background:none;font:inherit;text-align:left;color:#1b1526;cursor:pointer;transition:background .25s,border-color .25s}#wat-imp .bdrow.on{background:#f6f3fc;border-color:#d9d3ec}#wat-imp .bdrow:focus-visible{outline:2px solid #6152a0;outline-offset:2px}#wat-imp .bdk{width:14px;height:14px;border-radius:3px}#wat-imp .bdn b,#wat-imp .bdv b{display:block;font-size:16px;color:#1b1526}#wat-imp .bdn small,#wat-imp .bdv small{display:block;font-size:13px;line-height:1.35;color:#5b6478}#wat-imp .bdv{text-align:right;white-space:nowrap}#wat-imp .bdch{width:10px;height:10px;border-right:2px solid #6152a0;border-bottom:2px solid #6152a0;transform:rotate(45deg);margin-top:-4px;transition:transform .25s}#wat-imp .bdrow[aria-expanded=true] .bdch{transform:rotate(-135deg);margin-top:4px}#wat-imp .bdits{list-style:none;margin:0 0 6px;padding:2px 10px 6px 36px;display:grid;gap:4px}#wat-imp .bdits[hidden]{display:none}#wat-imp .bdits li{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:12px;font-size:14px;line-height:1.4;color:#3a3245}#wat-imp .bdits li span:last-child{white-space:nowrap;color:#5b6478}#wat-imp .bdsvg path{transition:transform .3s cubic-bezier(.3,1.4,.5,1),opacity .25s;cursor:pointer}#wat-imp .bdcn{position:absolute;left:0;top:0;width:100%;height:100%;pointer-events:none;overflow:visible}@media (prefers-reduced-motion:reduce){#wat-imp .bdsvg path,#wat-imp .bdrow,#wat-imp .bdch{transition:none}}#wat-imp .bdnote{margin:16px 0 0;font-size:14px;color:#5b6478}@media(max-width:700px){#wat-imp .bdg{grid-template-columns:minmax(0,1fr);gap:20px}#wat-imp .bdfig{width:min(240px,70%);margin:0 auto}}
#wat-imp .fmbud{display:flex;align-items:flex-start;gap:12px;flex-wrap:wrap;margin:0 0 20px;padding-bottom:16px;border-bottom:1px solid #d9d3ec}#wat-imp .fmbud>div{flex:1 1 220px;min-width:0;display:grid;gap:6px}#wat-imp .fmbud p{display:flex;justify-content:space-between;align-items:baseline;gap:12px;margin:0;font-size:16px;font-weight:600;line-height:1.4;color:#3a3245}#wat-imp .fmbud b{font-size:22px;font-weight:800;white-space:nowrap;color:#1b1526;font-variant-numeric:tabular-nums}#wat-imp .fmbud .fmee b{color:#3b6fb3}#wat-imp .fmbud .fmph{position:relative}#wat-imp .fmbud .fmph b{color:#3a3245}#wat-imp .fmbud .fmbep{padding-top:6px;border-top:1px solid #cfc8e6}#wat-imp .fminf{position:relative;display:inline-flex;align-items:center;justify-content:center;width:18px;height:18px;margin:0 0 0 8px;padding:0;border:1px solid #9b90c9;border-radius:50%;background:#fff;color:#6152a0;font:italic 700 12px/1 Georgia,serif;vertical-align:2px;cursor:pointer}#wat-imp .fminf::before{content:'';position:absolute;inset:-13px}#wat-imp .fminf:hover,#wat-imp .fminf[aria-expanded=true]{background:#ece7f7}#wat-imp .fminf:focus-visible{outline:2px solid #6152a0;outline-offset:2px}#wat-imp .fmbud .fmph{flex-wrap:wrap}#wat-imp .fmphtip{display:none;width:300px;padding:10px 12px;border-radius:8px;background:#1b1526;color:#f6f3fc;font-size:14px;font-weight:400;line-height:1.4;box-shadow:0 8px 24px rgba(27,21,38,.18)}#wat-imp .fmphtip.on{display:block}#wat-imp .fmphtip.out{position:absolute;z-index:6;right:calc(100% + 44px);top:50%;transform:translateY(-50%)}#wat-imp .fmphtip.in{order:3;flex:1 0 100%;width:auto;margin:4px 0 2px}#wat-imp .fmbud .fmpl b{color:#6152a0}#wat-imp .fmvr.fmfx{padding:10px 0 8px}#wat-imp .fmvr.fmfx b{color:#1b1526}#wat-imp .fmvr.fmfx small{grid-column:1/-1;font-size:13px;line-height:1.4;color:#5b6478}#wat-imp .fmbreset{min-height:44px;padding:0 16px;border:1px solid #cfc8e6;border-radius:6px;background:#f6f3fc;color:#6152a0;font:inherit;font-size:14px;font-weight:600;cursor:pointer}#wat-imp .fmbreset:hover{background:#ece7f7}#wat-imp .fmbreset[hidden]{display:none}#wat-imp h4:not(.ttl){font-family:inherit!important}#wat-imp .fmrep h4{margin:0 0 8px;font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#6152a0}#wat-imp .fmrep table{width:100%;border-collapse:collapse;margin:0 0 20px;font-size:15px;font-variant-numeric:tabular-nums}#wat-imp .fmrep th{text-align:left;font-weight:500;color:#3a3245;padding:6px 12px 6px 0}#wat-imp .fmrep th em{font-style:normal;color:#6b6478;font-size:13px;margin-left:4px}#wat-imp .fmrep td{text-align:right;white-space:nowrap;font-weight:700;color:#1b1526;padding:6px 0}#wat-imp .fmrep td small{display:block;font-size:12px;font-weight:500;color:#6b6478}#wat-imp .fmrep tbody tr+tr th,#wat-imp .fmrep tbody tr+tr td{border-top:1px solid #ece7f7}#wat-imp .fmrep tfoot th,#wat-imp .fmrep tfoot td{border-top:2px solid #cfc8e6;font-weight:700;color:#1b1526}#wat-imp .fmrep .fmmsg{margin:0 0 16px;font-size:15px;color:#1b1526}#wat-imp .fmmore{display:inline-flex;align-items:center;gap:6px;min-height:44px;padding:0;border:0;background:none;color:#6152a0;font:inherit;font-size:15px;font-weight:600;cursor:pointer}#wat-imp .fmmore:hover{text-decoration:underline}#wat-imp .fmmore:focus-visible{outline:2px solid #6152a0;outline-offset:2px}#wat-imp .fmmore span{transition:transform .2s}#wat-imp .fmmore.on span{transform:rotate(180deg)}#wat-imp .fmdet{margin-top:12px}#wat-imp .fmctl{display:grid;grid-template-columns:auto minmax(0,1fr);gap:8px 48px;align-items:end;margin:8px 0 24px}#wat-imp .fmctr{display:flex;flex-direction:column;gap:10px;min-width:0;max-width:560px}#wat-imp .fmctl .fmlive{position:static;transform:none;margin-top:6px}#wat-imp .fmctl .fmdw{min-height:0}#wat-imp .fmdrow input.fmdial{text-align:right}#wat-imp .fmdl{margin-bottom:21px}#wat-imp .fmctl .fmdw{display:none}#wat-imp .fmctr.fmbeside{position:absolute;z-index:2;max-width:none;cursor:default}#wat-imp .fmctl:has(> .fmdw:only-child){display:none}#wat-imp .fmctr .fmpop{align-self:flex-start;margin:0}#wat-imp .fmctr .fmzones{margin:0 0 -24px;height:18px}#wat-imp .fmctr .fmzones::after{display:none}#wat-imp .fmctr .fmzc,#wat-imp .fmctr .fmzp{top:1px;opacity:0;transition:opacity .25s}#wat-imp .fmctr .fmbez{margin-top:-4px;height:auto;padding-bottom:34px}#wat-imp .fmctr .fmbe{top:9px;bottom:9px}@media (prefers-reduced-motion:reduce){#wat-imp .fmctr .fmbe,#wat-imp .fmctr .fmzc,#wat-imp .fmctr .fmzp{transition:none}}#wat-imp .fmadj{font:15px/1.2 Anton,Impact,sans-serif;letter-spacing:.04em;text-transform:uppercase;color:#6152a0;margin:0 0 34px}#wat-imp .fmctr .fmticks{opacity:1;top:calc(100% - 4px)}#wat-imp .fmtrack .fmpop{position:absolute;top:calc(100% + 24px);bottom:auto;z-index:3;margin:0;white-space:normal;width:max-content;max-width:100%;box-sizing:border-box;overflow-wrap:anywhere;transform:translateY(-6px) scale(.96);transform-origin:var(--ax,22px) top}#wat-imp .fmtrack .fmpop::after{left:var(--ax,29px);margin-left:-7px;top:auto;bottom:100%;border-top-color:transparent;border-bottom-color:#6152a0}#wat-imp .fmtrack .fmpop.on{transform:none}#wat-imp .fmctr .fmbx b{display:none}#wat-imp .fmctr .fmbx{top:-10px}#wat-imp .fmctr .fmbx span{line-height:1}#wat-imp .fmbet{position:absolute;bottom:calc(100% - 4px);transform:translateX(-50%);font-size:13px;font-weight:700;line-height:1;color:#1b1526;white-space:nowrap;pointer-events:none}#wat-imp .fmprof{position:absolute;top:calc(100% - 4px);transform:translateX(-50%);font-size:12px;line-height:1;color:#6b6478;white-space:nowrap;pointer-events:none}#wat-imp .fmctr .fmzc{padding-right:36px}#wat-imp .fmctr .fmzp{padding-left:36px}#wat-imp .fmthv{position:absolute;bottom:calc(100% - 4px);font-size:18px!important;left:0;transform:translateX(-50%);font-weight:700;font-size:16px;line-height:1;color:#6152a0;white-space:nowrap;font-variant-numeric:tabular-nums;pointer-events:none}#wat-imp .fmctr .fmlive{position:static;transform:none;margin-top:6px;left:auto;top:auto}#wat-imp .fmside>.fmctr{max-width:none;margin:0 0 16px}#wat-imp .fmlive.fmfree{position:absolute;transform:translateY(-50%);margin:0;flex-direction:column;align-items:center;gap:8px}@media(max-width:700px){#wat-imp .fmctl{grid-template-columns:minmax(0,1fr);gap:16px}#wat-imp .fmctr{max-width:none}}#wat-imp .fmdet[hidden]{display:none}
#wat-imp .fmbx{position:absolute;top:0;left:calc(9px + (100% - 18px) * var(--be,.4));transform:translateX(-50%);display:flex;flex-direction:column;align-items:center;white-space:nowrap}
#wat-imp .fmbx b{font-size:13px;font-weight:700;color:#1b1526}
#wat-imp .fmbx .fmcl,#wat-imp .fmbx .fmpl{position:absolute;top:0;font-size:12px;font-weight:600;color:#5b6478}
#wat-imp .fmbx .fmcl{right:100%;padding-right:8px}
#wat-imp .fmbx .fmpl{left:100%;padding-left:8px;color:#6152a0}

#wat-imp .ttl{font-family:Anton,Impact,sans-serif!important}
#wat-imp h1,#wat-imp h2,#wat-imp h3,#wat-imp h4{color:inherit}
#wat-imp .sb{top:calc(var(--wat-hh,60px) - 1px)!important;z-index:40!important;background:#1b1526!important;box-shadow:0 -2px 0 #1b1526}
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
body = body.replace('<section id="top" class="hero"', '<section id="impact-top" class="hero"')
# live raised bar
body = body.replace('<div style="width:21%;background:#6152a0', '<div data-imp="raised" style="width:21%;background:#6152a0')
body = body.replace('<div style="width:22%;background:#9a8fd0', '<div data-imp="rough" style="width:22%;background:#9a8fd0')
body = body.replace('<div style="width:57%;background:#d9d3ec', '<div data-imp="final" style="width:57%;background:#d9d3ec')
body = re.sub(r'<p style="margin:6px 0 0;font-size:14px;color:#4a4160">About \$342K raised \(sample figure\).*?</p>',
              '<p data-imp="note" style="margin:6px 0 0;font-size:14px;color:#4a4160">These are projections. If we raise less through donations, or the budget changes, the profit split may change.</p>', body)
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
      if (!on) on = links[0]; /* above the campaign (the banner), the campaign is highlighted first (Nirvan) */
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
  /* Pledge's donate pop-up: any data-plg-action="donate" button opens it right here */
  if (!document.querySelector('script[src*="pledge.to/embed/widget.js"]')) { var plg = document.createElement('script'); plg.src = 'https://www.pledge.to/embed/widget.js'; plg.async = true; document.head.appendChild(plg); }
  /* Join us: the full truthnotdare.org sign-up (same fields, same list), opened here instead of sending people away */
  (function () {
    var URL = 'https://script.google.com/macros/s/AKfycbzGF-9HrQgbF6EgF4mtYgQtCPdh9nTEWu1xer5dA-OEtQLY5sOaI3MMJdowVzZrRtX-4Q/exec';
    var ROLES = ['Funder', 'Organization', 'Educator', 'Parent', 'Student', 'Harm reduction', 'Drug policy reform', 'Clinician', 'Researcher', 'Journalist / media', 'Artist / creator', 'Faith leader', 'Veteran', 'Law enforcement'];
    var IG = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.4" cy="6.6" r="1" fill="currentColor" stroke="none"/></svg>';
    var d = document.createElement('div'); d.className = 'jdlg'; d.hidden = true; d.setAttribute('role', 'dialog'); d.setAttribute('aria-modal', 'true'); d.setAttribute('aria-labelledby', 'jtitle');
    d.innerHTML = '<div class="jcard"><button type="button" class="jx" aria-label="Close">&times;</button><form novalidate>' +
      '<label class="jhp" aria-hidden="true">Leave this empty<input name="bot-field" tabindex="-1" autocomplete="off"></label>' +
      '<div class="j1"><h3 id="jtitle">Join us to get involved</h3><p class="jsub">Join our campaign for safe, honest drug education.</p>' +
      '<div class="ja"><label class="jf"><span>Name</span><input name="name" type="text" autocomplete="name" placeholder="Your name" maxlength="100"></label>' +
      '<label class="jf"><span>Email</span><input name="email" type="email" autocomplete="email" placeholder="you@example.com" required maxlength="254"></label>' +
      '</div>' +
      '<div class="jb"><fieldset class="jroles"><legend>I&#39;m a&hellip; <span class="jmute">(check all that apply)</span></legend>' + ROLES.map(function (r) { return '<label><input type="checkbox" name="role" value="' + r + '"><span>' + r + '</span></label>'; }).join('') + '</fieldset>' +
      '<label class="jf"><span>How would you like to get involved?</span><textarea name="note" rows="3" maxlength="2000" placeholder="A few words about your interest, experience, or ideas to help"></textarea><small class="jcount" hidden></small></label>' +
      '<div class="jf jcontact"><span id="jcl">Additional contact info <span class="jmute">(optional)</span></span>' +
      '<input name="phone" type="tel" autocomplete="tel" placeholder="Phone number" maxlength="30" aria-labelledby="jcl">' +
      '<label class="jsms" hidden><input type="checkbox" name="sms" value="yes"><span>Text me updates. Msg &amp; data rates may apply. Reply STOP to opt out.</span></label>' +
      '<button type="button" class="jaddbtn"><span class="jplus" aria-hidden="true">+</span>Add your address</button>' +
      '<div class="jaddr" hidden><input aria-label="Street address" name="street" type="text" autocomplete="address-line1" placeholder="Street address" maxlength="120">' +
      '<div class="jrow"><input aria-label="City" name="city" type="text" autocomplete="address-level2" placeholder="City" maxlength="60"><input aria-label="State / Region" name="state" type="text" autocomplete="address-level1" placeholder="State" maxlength="60"></div>' +
      '<div class="jrow"><input aria-label="ZIP / Postal code" name="zip" type="text" autocomplete="postal-code" placeholder="ZIP" maxlength="20"><input aria-label="Country" name="country" type="text" autocomplete="country-name" placeholder="Country" maxlength="60"></div></div>' +
      '<label class="jig"><span class="jat" aria-hidden="true">@</span><input name="instagram" type="text" autocomplete="off" autocapitalize="none" spellcheck="false" placeholder="Your Instagram handle" maxlength="40" aria-label="Instagram handle"></label></div>' +
      '</div><div class="jact"><button type="submit" class="jgo jwide jsend">Join us</button></div></div>' +
      '<div class="j3" hidden><h3>Thank you for joining us</h3><p class="jsub">Please connect with us and share with friends.</p>' +
      '<div class="jfollow"><a class="jbtn" href="https://www.instagram.com/truthnotdare_org/" target="_blank" rel="noopener">' + IG + '<span>Follow @truthnotdare_org</span></a><a class="jbtn" href="https://www.instagram.com/whatatrip.film/" target="_blank" rel="noopener">' + IG + '<span>Follow @whatatrip.film</span></a></div>' +
      '<div class="jshare"><button type="button" class="jsharebtn" aria-expanded="false">Share this with a friend</button><div class="jopts" hidden><a data-net="email">Email</a><a data-net="sms">Text</a><a data-net="whatsapp" target="_blank" rel="noopener">WhatsApp</a><a data-net="facebook" target="_blank" rel="noopener">Facebook</a><a data-net="x" target="_blank" rel="noopener">X</a><a data-net="linkedin" target="_blank" rel="noopener">LinkedIn</a><button type="button" class="jcopy">Copy link</button></div></div>' +
      '<p class="jclose"><button type="button" class="jskip jdone">Close</button></p></div>' +
      '<p class="jmsg" aria-live="polite"></p></form></div>';
    root.appendChild(d);
    var f = d.querySelector('form'), el = f.elements, msg = d.querySelector('.jmsg'), saved = null, p1 = null, back = null;
    var h3 = d.querySelector('#jtitle'), sub = d.querySelector('.j1 .jsub'), ja = d.querySelector('.ja'), jb = d.querySelector('.jb'), sendB = d.querySelector('.jsend');
    var addBtn = d.querySelector('.jaddbtn'), addr = d.querySelector('.jaddr'), sms = d.querySelector('.jsms'), cnt = d.querySelector('.jcount');
    function send(o) { var b = JSON.stringify(o); return fetch(URL, { method: 'POST', body: b }).then(function (r) { return r.json(); }).then(function (j) { return !!(j && j.ok); }).catch(function () { return fetch(URL, { method: 'POST', mode: 'no-cors', body: b }).then(function () { return true; }, function () { return false; }); }); }
    function v(n) { return el[n] ? el[n].value.trim() : ''; }
    function focusIn(box) { var t = box.querySelector('input:not([tabindex]):not([type=checkbox]),.jgo,.jbtn'); if (t) t.focus(); }
    function step(n) { d.querySelector('.j1').hidden = n === 3; d.querySelector('.j3').hidden = n !== 3; focusIn(n === 3 ? d.querySelector('.j3') : ja); }
    function reset() { f.reset(); saved = null; p1 = null; addr.hidden = true; addBtn.hidden = false; sms.hidden = true; cnt.hidden = true; sendB.disabled = false; h3.textContent = 'Join us to get involved'; sub.textContent = 'Join our campaign for safe, honest drug education.'; }
    function finish() { reset(); msg.textContent = ''; step(3); }
    function open(e) { e.preventDefault(); back = document.activeElement; msg.textContent = ''; if (!d.querySelector('.j3').hidden) reset(); d.hidden = false; document.documentElement.style.overflow = 'hidden'; document.documentElement.classList.add('wat-jopen'); /* lift the page above the pinned site menu so nothing clips the form */ step(1); }
    function close() { d.hidden = true; document.documentElement.style.overflow = ''; document.documentElement.classList.remove('wat-jopen'); if (!d.querySelector('.j3').hidden) { reset(); d.querySelector('.j3').hidden = true; d.querySelector('.j1').hidden = false; } if (back && back.focus) back.focus(); }
    root.querySelectorAll('[data-join]').forEach(function (a) { a.addEventListener('click', open); });
    d.querySelector('.jx').addEventListener('click', close); d.querySelector('.jdone').addEventListener('click', close);
    d.addEventListener('click', function (e) { if (e.target === d) close(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !d.hidden) close(); });
    addBtn.addEventListener('click', function () { addBtn.hidden = true; addr.hidden = false; addr.querySelector('input').focus(); });
    el['phone'].addEventListener('input', function () { var has = el['phone'].value.trim() !== ''; sms.hidden = !has; if (!has) el['sms'].checked = false; });
    el['note'].addEventListener('input', function () { var n = el['note'].value.length; cnt.hidden = n < 1500; cnt.textContent = n.toLocaleString() + ' / 2,000'; });
    f.addEventListener('submit', function (e) { /* one screen: part 1 (name + email) then part 2 (the rest), the same two payloads truthnotdare.org sends */
      e.preventDefault(); msg.textContent = '';
      if (!saved) {
        var em = el['email']; if (!em.value || !em.checkValidity()) { msg.textContent = 'Please enter a valid email address.'; em.focus(); return; }
        saved = { name: v('name'), email: em.value.trim() };
        p1 = send({ name: saved.name, email: saved.email, role: '', note: '', 'bot-field': el['bot-field'].value, page: location.href });
      }
      var roles = [].map.call(f.querySelectorAll('input[name="role"]:checked'), function (c) { return c.value; }).join(', ');
      var data = { update: 1, name: saved.name, email: saved.email, role: roles, note: v('note'), phone: v('phone'), sms: el['sms'].checked ? 1 : 0,
        street: v('street'), city: v('city'), state: v('state'), zip: v('zip'), country: v('country'), instagram: v('instagram').replace(/^@+/, ''), 'bot-field': el['bot-field'].value, page: location.href };
      var extra = roles || data.note || data.phone || data.instagram || (data.street + data.city + data.state + data.zip + data.country);
      sendB.disabled = true; msg.textContent = 'Sending…';
      p1.then(function (ok) { return extra ? send(data) : (ok || send({ update: 1, name: saved.name, email: saved.email, page: location.href })); }).then(function (ok) { if (ok) finish(); else { sendB.disabled = false; msg.textContent = 'That didn’t go through. Please try again.'; } });
    });
    /* share options on the thank-you screen (same wording as truthnotdare.org) */
    var SU = 'https://truthnotdare.org', enc = encodeURIComponent;
    var LEAD = 'Remember D.A.R.E.? It’s time for honest drug education, including the real risks as well as healing potential of psychedelics. ';
    var PL = LEAD + 'I just joined T.R.U.T.H. Not D.A.R.E., co-founded by MAPS founder Rick Doblin and launching with the film WHAT A TRIP. Join me:';
    var XT = LEAD + 'I just joined T.R.U.T.H. Not D.A.R.E., co-founded by @RickDoblin and launching with the film @WhataTripFilm. Join me:';
    var L = { email: 'mailto:?subject=' + enc('T.R.U.T.H. Not D.A.R.E.') + '&body=' + enc(PL + ' ' + SU), sms: 'sms:?&body=' + enc(PL + ' ' + SU), whatsapp: 'https://wa.me/?text=' + enc(PL + ' ' + SU),
      facebook: 'https://www.facebook.com/sharer/sharer.php?u=' + enc(SU), x: 'https://twitter.com/intent/tweet?text=' + enc(XT) + '&url=' + enc(SU), linkedin: 'https://www.linkedin.com/sharing/share-offsite/?url=' + enc(SU) };
    d.querySelectorAll('[data-net]').forEach(function (a) { a.href = L[a.dataset.net]; });
    var sb = d.querySelector('.jsharebtn'), so = d.querySelector('.jopts');
    sb.addEventListener('click', function () { so.hidden = !so.hidden; sb.setAttribute('aria-expanded', String(!so.hidden)); });
    var cp = d.querySelector('.jcopy'); cp.addEventListener('click', function () { if (navigator.clipboard) navigator.clipboard.writeText(SU).then(function () { cp.textContent = 'Link copied!'; setTimeout(function () { cp.textContent = 'Copy link'; }, 2200); }); });
  })();
  /* the gift: hover anywhere on its card and the big gift holds the little one out; it opens its
     eyes, smiles, blinks, closes them again; leave and it is pulled back in. Phones have no
     hover, so there it happens when the card scrolls into view. */
  var gift = root.querySelector('svg.gift');
  if (gift) {
    var gbox = gift.closest('.mhead') || gift.closest('a') || gift.parentElement; /* the whole purple box is the hover area (Nirvan) */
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
      { a: 180, b: 360, c: '#8796ca', ink: '#1b1526', t: 'Creative team · 50%', d: 'Half of all profit goes to the creative team, as on any film, and helps compensate folks who spent 13+ years working on this without pay. The creative team includes Interconnected Media (the film’s directors and producers) and Protozoa Pictures (Darren Aronofsky’s production company).' },
      { a: 86.4, b: 180, c: '#33697f', ink: '#fff', t: 'Filmmaker sweat equity pool · 26%', d: 'Set aside for the filmmaking team, who have put in cash, sweat equity and deferred pay over 13+ years as their investment in the film. (53% of the budget.)' },
      { a: 0, b: 86.4, c: '#6152a0', ink: '#fff', t: 'Philanthropic donor equity pool · 24%', d: 'Raised as tax-deductible gifts, this pool earns equity in proportion to the share of the film it funds (47% of the budget). If the film makes a profit, that share funds our social impact campaign, with the potential for up to a 25% return above the original gifts.' }
    ];
    var slices = [].slice.call(pie.querySelectorAll('.psl'));
    var labs = [].slice.call(pie.querySelectorAll(':scope > span'));
    var keys = [].slice.call(card.querySelectorAll('.pkey')).sort(function (x, y) { return (+x.dataset.i || 0) - (+y.dataset.i || 0); }); /* each key lights its own slice */
    var NS = 'http://www.w3.org/2000/svg';
    var conn = document.createElementNS(NS, 'svg'); conn.setAttribute('class', 'pconn'); conn.setAttribute('aria-hidden', 'true');
    var line = document.createElementNS(NS, 'path'), dot = document.createElementNS(NS, 'circle');
    dot.setAttribute('r', '5'); conn.appendChild(line); conn.appendChild(dot); card.appendChild(conn);
    var act = -1, drawT = 0;
    keys.forEach(function (k, j) { if (SL[j]) k.style.setProperty('--ink', SL[j].ink); });
    labs.forEach(function (l) { l.dataset.t0 = l.style.transform || 'translate(-50%,-50%)'; });
    var mid = function (i) { return (SL[i].a + SL[i].b) / 2 * Math.PI / 180; };
    /* the financiers' half splits by who funded the production budget (Nirvan): the pie redraws when the budget sliders move */
    root.addEventListener('wat-eq', function (ev) { var f = ev.detail.f, im = ev.detail.i, cut = 180 - 360 * f, /* financiers' half on the right, like the profit tower and the cascade (Nirvan) */ P = function (d) { var r = d * Math.PI / 180; return (230 * Math.sin(r)).toFixed(2) + ' ' + (-230 * Math.cos(r)).toFixed(2); };
      SL[1].a = cut; SL[2].b = cut; var pf = Math.round(f * 100), pi = Math.round(im * 100);
      SL[1].t = 'Filmmaker sweat equity pool · ' + pf + '%'; SL[2].t = 'Philanthropic donor equity pool · ' + pi + '%';
      SL[1].d = SL[1].d.replace(/\(\d+% of the budget\.\)/, '(' + Math.round(f * 200) + '% of the budget.)'); SL[2].d = SL[2].d.replace(/\(\d+% of the budget\)/, '(' + Math.round(im * 200) + '% of the budget)');
      if (slices[1]) slices[1].setAttribute('d', 'M0 0 L' + P(cut) + ' A230 230 0 0 1 0.0 230.0 Z'); if (slices[2]) slices[2].setAttribute('d', 'M0 0 L0.0 -230.0 A230 230 0 0 1 ' + P(cut) + ' Z');
      [1, 2].forEach(function (j) { var l = labs[j]; if (!l) return; var k = mid(j); l.style.left = (50 + 33 * Math.sin(k)).toFixed(1) + '%'; l.style.top = (50 - 33 * Math.cos(k)).toFixed(1) + '%'; });
      pie.setAttribute('aria-label', 'Film equity profit split: creative team 50%; financiers 50%, made up of filmmaker equity ' + pf + '% and philanthropy ' + pi + '%'); });
    var draw = function (i) {
      conn.classList.remove('on');
      if (i < 0 || !keys[i] || window.innerWidth < 821) return;
      var cr = card.getBoundingClientRect(), kr = keys[i].getBoundingClientRect(), pr = pie.getBoundingClientRect();
      var l = labs[i] ? labs[i].querySelector('.ttl') || labs[i] : null, lr = l ? l.getBoundingClientRect() : pr;
      var x0 = kr.left - cr.left - 6, y0 = kr.top - cr.top + 14;
      var ax = lr.right - cr.left + 6, ay = lr.top - cr.top + lr.height / 2;
      var bend = pr.right - cr.left + 24;
      var pcx = pr.left - cr.left + pr.width / 2, pcy = pr.top - cr.top + pr.height / 2, rr = pr.width / 2 + 14 * pr.width / 480, km = mid(i), pd;
      if (Math.sin(km) > 0) { if (km > Math.PI / 2) km = Math.max(Math.PI / 2, SL[i].a * Math.PI / 180 + 0.14); ax = pcx + rr * Math.sin(km); ay = pcy - rr * Math.cos(km); pd = ' L' + ax + ' ' + ay; } /* right-hand slices: straight to the slice's outer edge */
      else { var ka = SL[i].b * Math.PI / 180 - 0.14, ty = pr.top - cr.top - 14; ax = pcx + rr * Math.sin(ka); ay = pcy - rr * Math.cos(ka); pd = ' L' + bend + ' ' + ty + ' L' + ax + ' ' + ty + ' L' + ax + ' ' + ay; } /* the left half: over the top, never across the pie */
      line.setAttribute('d', 'M' + x0 + ' ' + y0 + ' L' + bend + ' ' + y0 + pd);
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
     Simple fixed model (Nirvan, Dec 15): $500K costs off the top + $2.9M payback = $3.4M break-even;
     every dollar above $3.4M is profit. DIST and ONGOING (shares of every dollar) stay at 0 unless he asks. */
  (function () {
    var fm = root.querySelector('.fm'); if (!fm) return;
    /* Simple fixed model (Nirvan, Dec 15). Money fills each bucket in turn; every bucket fills in proportion.
       Donations are never paid back, so break-even = costs + $1.8M payback ($2.3M), not the $3.4M budget.
       INVEST = filmmaker cash invested ($450K, Nirvan); DEFER = the rest of the $1.8M. */
    var COSTS = 200000, INVEST = 450000, DEFER = 1350000, DONATED = 1600000, RET = 0.25, SPLIT = [0.50, 0.26, 0.24], ADMIN = 0; /* admin is now part of marketing costs (Nirvan, Dec 16): profit splits 50/26/24 */
    var IMPACT_CAP, PMAX;                               /* profit that fills the impact pool */
    var SIZES, BE, CAPE, STEPS;                                                     /* set by model(): the marketing budget is adjustable */
    function nearest(e) { var b = 0; for (var i = 1; i < STEPS.length; i++) if (Math.abs(STEPS[i] - e) < Math.abs(STEPS[b] - e)) b = i; return b; }
    var q = function (k) { return root.querySelector('[data-fm="' + k + '"]'); };
    var rows = [].slice.call(root.querySelectorAll('.fmr')), fills = rows.map(function (r) { return r.querySelector('.fmf'); });
    var prow = root.querySelector('.fm4');
    var ks = [].slice.call(root.querySelectorAll('.fmk')), kf = ks.map(function (k) { return k.querySelector('i'); }), KL = [30, 30, 30, 30];
    var bands = [].slice.call(root.querySelectorAll('.fmrw')), pp = root.querySelector('.fmpp'), ppi = pp.querySelector('i');
    var sl = root.querySelector('.fmsl'), btn = root.querySelector('.fmplay'), card = root.querySelector('.fmcard');
    function moneyFull(n) { return '$' + Math.round(Math.max(0, n)).toLocaleString('en-US'); }
    function money(n) { n = Math.max(0, n);
      if (n >= 995000) { if ([INVEST, DEFER, DONATED].some(function (f) { return Math.abs(n - f) < 1; }) && Math.round(n / 1e4) % 10) return '$' + (Math.round(n / 1e4) / 100).toFixed(2) + 'M'; return '$' + (Math.round(n / 1e5) / 10).toFixed(1) + 'M'; } /* one decimal, always ($4.0M), so moving figures never change width; only the fixed budget lines (deferred pay $1.35M) keep two (Nirvan, Dec 18) */
      if (n >= 1e3) return '$' + Math.round(n / 1e3).toLocaleString('en-US') + 'K'; return '$' + Math.round(n); }
    /* profit (Nirvan, Dec 15): 5% off the top for ongoing admin and fees, then the rest splits 50/26/24;
       the impact share stops once it is full and the rest goes 50:26 */
    function split(P) { var adm = P * ADMIN, net = P - adm, imp = Math.min(net * SPLIT[2], IMPACT_CAP), rest = net - imp;
      return [rest * SPLIT[0] / (SPLIT[0] + SPLIT[1]), rest * SPLIT[1] / (SPLIT[0] + SPLIT[1]), imp, adm]; }
    /* how much of the money m has reached each bucket, then profit */
    function pour(m) { var out = [], left = m; SIZES.forEach(function (z) { var f = Math.min(Math.max(left, 0), z); out.push(f); left -= z; }); out.push(Math.max(left, 0)); return out; }
    /* the marketing and distribution budget sets break-even (budget + $1.8M payback) and the slider's end */
    /* Nirvan (Dec 16): philanthropy goal $1.6M; above it, 5% of each extra dollar adds to marketing and 95% funds the impact campaign up front */
    var RING_T = 1.2, PLAYED = -1; /* seconds for profit to run round the split ring */
    var LINK = true, GOAL = 1600000, EXTRA = 0, MKTX = 0, UPF = 0;
    function budget() {
      EXTRA = Math.max(0, DONATED - GOAL); MKTX = EXTRA * 0.05; UPF = EXTRA - MKTX;
      var don = Math.min(DONATED, GOAL), fm = INVEST + DEFER, prod = don + fm, mk = MKTX, tot = prod + mk + UPF; /* marketing and distribution is a line inside the budget now (Nirvan); only the 5% of donations above the goal is added on top */
      function mm(n) { return n >= 1e6 ? '$' + parseFloat((n / 1e6).toFixed(3)) + 'M' : money(n); } /* $1.6M, not $1.62M */
      function b(n, h) { root.querySelectorAll('[data-bud="' + n + '"]').forEach(function (e) { e.textContent = h; }); }
      function w(n, v) { var e = root.querySelector('[data-bseg="' + n + '"]'); if (e) { e.style.width = 'auto'; e.style.flex = Math.round(v / 1000) + ' 1 0px'; e.hidden = v <= 0; } }
      b('tot', mm(tot)); b('capf', moneyFull(DONATED * (1 + RET))); b('dnf', mm(DONATED)); b('rtf', mm(DONATED * RET)); /* the big gold number: up to 125% of philanthropy raised, follows the slider (Nirvan) */ b('prod', mm(prod)); /* report: the film's own budget, like /budget (Nirvan); release marketing is repaid from earnings, not part of it */ b('don', mm(don)); b('fm', mm(fm)); b('mkt', mm(mk)); b('upf', mm(UPF));
      b('donp', Math.round(100 * don / prod) + '%'); b('fmp', Math.round(100 * fm / prod) + '%');
      SPLIT[1] = 0.5 * fm / prod; SPLIT[2] = 0.5 * don / prod; /* equity follows who funded the production budget (Nirvan): $1M of a $10M budget = 10% of the financiers' half = 5% */
      root.querySelectorAll('[data-eq]').forEach(function (e) { e.textContent = Math.round(100 * SPLIT[e.dataset.eq === 'i' ? 2 : 1]); });
      if (BNM) { BNM[1][1] = Math.round(100 * SPLIT[1]) + '%'; BNM[2][1] = Math.round(100 * SPLIT[2]) + '%'; }
      try { root.dispatchEvent(new CustomEvent('wat-eq', { detail: { f: SPLIT[1], i: SPLIT[2] } })); } catch (x) {}
      w('don', don); w('fm', fm); w('mkt', mk); w('upf', UPF);
      var br = root.querySelector('.fmbreset'); if (br && VDEF) br.hidden = !Object.keys(VDEF).some(function (k) { return VARS[k].get() !== VDEF[k]; }); /* Reset shows only once a budget figure was changed */
      if (typeof drawBud === 'function') drawBud(); var uf = root.querySelector('.fmupf'); if (uf) uf.hidden = UPF <= 0;
      var c1 = root.querySelector('[data-rp="uf"]'), c2 = root.querySelector('[data-rp="um"]'); if (c1) c1.textContent = money(UPF); if (c2) c2.textContent = money(MKTX);
    }

    /* step 1 budget pie (Nirvan): real /budget lines; marketing follows the projection tool; hover or tap a slice or a row to pop it out with a connector */
    var BDG = [
      { n: 'Pre-production', c: '#3a3245', it: [['Research, planning and early development', 40000]] },
      { n: 'Production', y: '2014 to 2028', c: '#6152a0', it: [['Development, access filming and principal photography since 2014', 1760000], ['Production and filming, fall 2026', 50000], ['Interviews and B-roll', 75000]] },
      { n: 'Post-production', y: '2026 to 2028', c: '#8796ca', it: [['Editing, Acts 1 to 3 and the final cut', 345000], ['Animation sequences', 100000], ['Color grading and finishing', 130000], ['Sound design and final mix', 150000], ['Original score and music licensing', 200000], ['Music and archival licensing', 100000], ['Titles, VFX and motion graphics', 100000]] },
      { n: 'Marketing and distribution', c: '#3b6fb3', mk: 1, it: [['Trailer, poster, festival delivery and distribution', 0]] },
      { n: 'Admin and legal fees', c: '#5b6478', it: [['Insurance, accounting, storage, platform and fiscal-sponsorship fees', 150000]] }], bdOn = -1, bdKey = '';
    function bdMoney(v) { return v >= 1e6 ? '$' + parseFloat((v / 1e6).toFixed(2)) + 'M' : '$' + Math.round(v / 1000) + 'K'; }
    function drawBud() { var box = root.querySelector('.bdpie'); if (!box) return; var sv = box.querySelector('.bdsvg'), lst = box.querySelector('.bdl');
      BDG[3].it[0][1] = COSTS; var tot = 0; BDG.forEach(function (g) { g.v = g.it.reduce(function (a, i) { return a + i[1]; }, 0); tot += g.v; });
      var key = BDG.map(function (g) { return g.v; }).join(); box.querySelectorAll('[data-bud="bt"]').forEach(function (e) { e.textContent = bdMoney(tot); });
      if (key === bdKey) return; bdKey = key; var a = 0, o = '';
      BDG.forEach(function (g, i) { var b = a + 2 * Math.PI * g.v / tot, lg = b - a > Math.PI ? 1 : 0, P = function (t, r) { return (r * Math.sin(t)).toFixed(2) + ' ' + (-r * Math.cos(t)).toFixed(2); }; g.m = (a + b) / 2;
        o += '<path data-i="' + i + '" d="M' + P(a, 100) + ' A100 100 0 ' + lg + ' 1 ' + P(b, 100) + ' L' + P(b, 58) + ' A58 58 0 ' + lg + ' 0 ' + P(a, 58) + 'Z" fill="' + g.c + '" stroke="#fff" stroke-width="1.5"/>'; a = b; });
      sv.innerHTML = o + '<text x="0" y="-4" text-anchor="middle" font-size="22" font-weight="700" fill="#1b1526">' + bdMoney(tot) + '</text><text x="0" y="16" text-anchor="middle" font-size="11" fill="#5b6478">film budget</text>';
      box.querySelector('.bdfig').setAttribute('aria-label', 'Film budget breakdown: ' + BDG.map(function (g) { return g.n + ' ' + Math.max(1, Math.round(100 * g.v / tot)) + '%'; }).join(', '));
      var open = [].map.call(lst.querySelectorAll('.bdrow'), function (r) { return r.getAttribute('aria-expanded') === 'true'; });
      lst.innerHTML = BDG.map(function (g, i) { return '<button type="button" class="bdrow" data-i="' + i + '" aria-expanded="' + (open[i] ? 'true' : 'false') + '"><span class="bdk" style="background:' + g.c + '"></span><span class="bdn"><b>' + g.n + '</b>' + (g.y ? '<small>' + g.y + '</small>' : '') + '</span><span class="bdv"><b>' + Math.max(1, Math.round(100 * g.v / tot)) + '%</b><small>' + bdMoney(g.v) + '</small></span><span class="bdch" aria-hidden="true"></span></button><ul class="bdits"' + (open[i] ? '' : ' hidden') + '>' + g.it.map(function (t) { return '<li><span>' + t[0] + '</span><span>' + bdMoney(t[1]) + '</span></li>'; }).join('') + '</ul>'; }).join('');
      bdShow(bdOn); }
    function bdShow(i) { var box = root.querySelector('.bdpie'); if (!box) return; bdOn = i; var cn = box.querySelector('.bdcn'), RMm = matchMedia('(prefers-reduced-motion: reduce)').matches;
      box.querySelectorAll('.bdsvg path').forEach(function (p) { var k = +p.dataset.i, g = BDG[k], on = k === i; p.style.opacity = i < 0 || on ? 1 : 0.35; p.style.transform = on && !RMm ? 'translate(' + (8 * Math.sin(g.m)).toFixed(1) + 'px,' + (-8 * Math.cos(g.m)).toFixed(1) + 'px)' : ''; });
      box.querySelectorAll('.bdrow').forEach(function (r) { r.classList.toggle('on', +r.dataset.i === i); });
      cn.innerHTML = ''; if (i < 0) return; var row = box.querySelector('.bdrow[data-i="' + i + '"]'), sv = box.querySelector('.bdsvg'), br = box.getBoundingClientRect(), sr = sv.getBoundingClientRect(), rr = row.getBoundingClientRect(); if (rr.left < sr.right) return; /* stacked on phones: no connector */
      var k = sr.width / 224, g = BDG[i], x1 = sr.left - br.left + (112 + 108 * Math.sin(g.m)) * k, y1 = sr.top - br.top + (112 - 108 * Math.cos(g.m)) * k, x2 = rr.left - br.left - 4, y2 = rr.top - br.top + rr.height / 2, mx = x2 - 24;
      cn.setAttribute('viewBox', '0 0 ' + br.width + ' ' + br.height);
      var cx = sr.left - br.left + 112 * k, cy = sr.top - br.top + 112 * k, R2 = 118 * k, d = 'M' + x1.toFixed(1) + ',' + y1.toFixed(1) + ' L' + mx.toFixed(1) + ',' + y2.toFixed(1);
      if (Math.sin(g.m) < 0.25) { var up = Math.cos(g.m) > 0, ey = up ? cy - R2 : cy + R2; if (Math.sin(g.m) >= 0) d = 'M' + x1.toFixed(1) + ',' + y1.toFixed(1) + ' L' + x1.toFixed(1) + ',' + ey.toFixed(1) + ' L' + mx.toFixed(1) + ',' + ey.toFixed(1) + ' L' + mx.toFixed(1) + ',' + y2.toFixed(1); /* a slice at the very top or bottom: straight out and across, the short way (Nirvan) */ else d = 'M' + x1.toFixed(1) + ',' + y1.toFixed(1) + ' L' + (cx + R2 * Math.sin(g.m)).toFixed(1) + ',' + (cy - R2 * Math.cos(g.m)).toFixed(1) + ' A' + R2.toFixed(1) + ' ' + R2.toFixed(1) + ' 0 0 ' + (up ? 1 : 0) + ' ' + cx.toFixed(1) + ',' + ey.toFixed(1) + ' L' + mx.toFixed(1) + ',' + ey.toFixed(1) + ' L' + mx.toFixed(1) + ',' + y2.toFixed(1); } /* slices on the left go round the outside of the ring, never across it */
      cn.innerHTML = '<path d="' + d + ' L' + x2.toFixed(1) + ',' + y2.toFixed(1) + '" fill="none" stroke="' + g.c + '" stroke-width="1.5" pathLength="1" style="stroke-dasharray:1;stroke-dashoffset:' + (RMm ? 0 : 1) + ';transition:stroke-dashoffset .35s ease-out"/><circle cx="' + x1.toFixed(1) + '" cy="' + y1.toFixed(1) + '" r="3" fill="' + g.c + '"/>';
      var pth = cn.querySelector('path'); if (!RMm) requestAnimationFrame(function () { requestAnimationFrame(function () { pth.style.strokeDashoffset = 0; }); }); }
    (function () { var box = root.querySelector('.bdpie'); if (!box) return;
      function idx(e) { var t = e.target.closest('[data-i]'); return t && box.contains(t) ? +t.dataset.i : -1; }
      box.addEventListener('mouseover', function (e) { var i = idx(e); if (i >= 0 && i !== bdOn) bdShow(i); });
      box.addEventListener('mouseleave', function () { bdShow(-1); });
      box.addEventListener('focusin', function (e) { var i = idx(e); if (i >= 0) bdShow(i); });
      box.addEventListener('click', function (e) { var i = idx(e); if (i < 0) return; var r = box.querySelector('.bdrow[data-i="' + i + '"]'), x = r.getAttribute('aria-expanded') !== 'true'; r.setAttribute('aria-expanded', x ? 'true' : 'false'); r.nextElementSibling.hidden = !x; bdShow(i); });
      box.addEventListener('keydown', function (e) { if (e.key === 'Escape' && bdOn >= 0) bdShow(-1); });
      addEventListener('resize', function () { if (bdOn >= 0) bdShow(bdOn); }); })();
    function model() {
      IMPACT_CAP = DONATED * (1 + RET); PMAX = IMPACT_CAP / (SPLIT[2] * (1 - ADMIN)) || 1;
      budget(); SIZES = [0, INVEST, DEFER]; BE = INVEST + DEFER; /* break-even $1.8M (Nirvan, Dec 17): the Marketing chamber stays, already full because the budget paid for it, and earnings pour past it */ CAPE = Math.ceil((BE + PMAX + 1e6) / 1e5) * 1e5; /* the slider runs $1M past the point where donors are repaid +25%, so visitors see the impact share stop (Nirvan) */
      /* slider: $50K steps up to break-even, $100K steps after it, ending exactly at the cap */
      STEPS = []; var v;
      for (v = 100000; v < BE; v += 100000) STEPS.push(v); /* $100K steps everywhere, so the figures never show two decimals (Nirvan, Dec 18) */ /* earnings start at $100K, not $0 (Nirvan) */
      STEPS.push(BE);
      for (v = Math.ceil(BE / 100000) * 100000; v < CAPE; v += 100000) if (v > BE) STEPS.push(v);
      STEPS.push(CAPE);
      card.style.setProperty('--be', STEPS.indexOf(BE) / (STEPS.length - 1));
      sl.max = STEPS.length - 1;
      q('be').textContent = money(BE); q('max').textContent = money(CAPE);
    }
    var EDEF = 3000000; /* default projected earnings (Nirvan: $3M, already ambitious) */ model(); sl.value = nearest(EDEF);
    var E = STEPS[+sl.value], raf = 0;
    /* st: e = earnings, f1 = first bucket fill, a0 = its amount, flow = money that has poured down, pipe = [0..1] x4 */
    var rep = {}; if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { sizeDial(); });
    function sizeDial() { var d = root.querySelector('.fmdial'); if (!d) return; var cs = getComputedStyle(d), cx = (rep.c = rep.c || document.createElement('canvas').getContext('2d')); cx.font = cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily; d.style.width = Math.ceil(Math.max.apply(null, [money(CAPE), '$88.8M', '$888K'].map(function (t) { return cx.measureText(t).width; })) + 10) + 'px'; } /* the big number is only as wide as itself, so its label sits right beside it */
    function rpt(n, h) { var el = root.querySelector('[data-rp="' + n + '"]'); if (el) el.innerHTML = h; }
    function render(st) {
      var e = st.e, flow = st.flow, b = pour(flow), P = b[3];
      fills[0].style.height = (st.f1 * 100) + '%';
      for (var i = 0; i < 3; i++) fills[i + 1].style.height = (SIZES[i] ? b[i] / SIZES[i] * 100 : 100) + '%'; /* each chamber fills from the bottom like liquid */
      var dr = st.dr || 0, dj = function (j) { return Math.min(1, Math.max(0, (dr - j * 0.12) / 0.52)); };
      ks.forEach(function (k, j) { var d = dj(j), f = Math.max(0, st.pipe[j] - d); k.classList.toggle('show', st.pipe[j] > 0); k.classList.toggle('flow', f > 0 && !st.done); var L = KL[j] || 30, up = L - 30; kf[j].style.top = (d * L - up) + 'px'; kf[j].style.height = (f * L) + 'px'; });
      var sp = split(P);
      /* the column keeps one height (Nirvan, Dec 16): only the dollar figures change; each band takes its true share (admin 5% stays a thin slice) */
      var T = innerWidth <= 600 ? 290 : 300, tot = sp[0] + sp[1] + sp[2] + sp[3];
      var SH = [0.475, 0.247, 0.228, 0.05];
      var dp = dj(4), live = P > 0 && dp < 1; pp.classList.toggle('on', live); pp.classList.toggle('flow', live && !st.done); ppi.style.top = (dp * 100) + '%';
      bands.forEach(function (g) { var n = +g.className.match(/fs(\d)/)[1]; g.querySelector('.fmst').classList.toggle('on', sp[n] > 0 && dp < 1); var share = tot > 0 ? sp[n] / tot : SH[n]; g.style.minHeight = Math.max(n === 3 ? 32 : 40, T * share) + 'px'; });
      q('a0').textContent = money(st.a0); q('a1').textContent = money(b[0]); q('a2').textContent = money(b[1]); q('a2b').textContent = money(b[2]);
      /* one running number: a loss (what is still unpaid) that shrinks and flips to profit past break-even */
      var net = flow - BE, a3 = q('a3');
      a3.textContent = net < -1 ? '−' + money(-net) + ' loss' : money(P) + ' profit';
      a3.classList.toggle('loss', net < -1); prow.classList.toggle('fmloss', net < -1);
      if (document.activeElement !== dial) dial.value = money(e);
      q('live').textContent = money(st.dial);
      (function () { var pb = pour(E), fp = split(pb[3]), k = E + '|' + BE + '|' + DONATED; if (rep.k === k) return; rep.k = k; /* the report shows the finished result for the chosen amount */
        function stp(paid, size) { return money(paid) + (size ? '<small>' + (paid >= size - 1 ? (size === SIZES[0] ? 'paid!' : 'repaid!') : paid > 0 ? 'of ' + money(size) : 'not yet paid') + '</small>' : ''); }
        rpt('m0', stp(pb[0], SIZES[0])); rpt('m1', stp(pb[1], SIZES[1])); rpt('m2', stp(pb[2], SIZES[2])); rpt('mt', money(BE)); rpt('be', money(BE)); rpt('ee', money(E)); var plv = E - BE, plr = root.querySelector('.fmpl'); if (plr) { plr.classList.toggle('loss', plv < 0); plr.querySelector('span').textContent = plv < 0 ? 'Estimated loss' : 'Estimated profit'; } rpt('pl', (plv < 0 ? '−' : '') + money(Math.abs(plv))); /* Nirvan: budget, projected earnings, then profit or loss */ var lsv = Math.max(0, BE - E), lsb = root.querySelector('.fmlos'); if (lsb) lsb.hidden = lsv < 1; rpt('ls', '−' + money(lsv)); for (var li = 0; li < 3; li++) { var un = Math.max(0, SIZES[li] - pb[li]), lr = root.querySelector('[data-lr="' + li + '"]'); if (lr) lr.hidden = un < 1; rpt('l' + li, '−' + money(un)); } /* below break-even the shortfall is a loss the producers and investors absorb (Nirvan), in red */
        rpt('p2', money(fp[2]) + (fp[2] >= IMPACT_CAP - 500 ? '<small>repaid in full</small>' : '')); rpt('p1', money(fp[1])); rpt('p0', money(fp[0])); rpt('pt', money(pb[3]));
        sizeDial(); })();
      q('r0').textContent = money(sp[0]); q('r1').textContent = money(sp[1]); q('r2').textContent = money(sp[2]); q('r3').textContent = money(sp[3]);
      /* the statement is about the finished result, never a live count (Nirvan): it fades in once the pour is done */
      var fb = pour(e); (function (flow, P, net, sp) {
      /* honest, tiered statements (Nirvan, Dec 16): what this amount would mean, from paying off marketing to an unbelievable success.
         The under-4% figure is Nirvan's pick: Stephen Follows, US independent films 1999-2018. */
      /* Dec 18 (Nirvan): a projection, never a report of what happened: every line starts "If the film earns $X" */
      var pb = pour(flow), M = SIZES[0], I = SIZES[1], Dp = SIZES[2], IF = 'If the film earns ' + money(flow) + ', ', PCT = Math.round(SPLIT[2] * 200) + '%', m = flow <= 100000 ? IF + 'it won\'t turn a profit, but most films don\'t. We will still have made the film.'
        : pb[0] < M * 0.995 ? IF + money(pb[0]) + ' would go toward the ' + money(M) + ' for marketing and getting the film out.'
        : pb[1] < I * 0.3 ? IF + 'the film is out in the world and starts paying back the producers. Even if it never earns another dollar, getting it seen was always the main goal.'
        : pb[1] < I - 1 ? IF + money(pb[1]) + ' of the ' + money(I) + ' the producers invested would be paid back.'
        : pb[2] < Dp * 0.1 ? IF + 'the producers\' ' + money(I) + ' cash investment would be paid back in full.'
        : flow < BE * 0.85 ? IF + 'the producers would be paid back, and the filmmakers would start being paid for 13+ years of work. Most films never earn a profit (less than 4% of indie films do).'
        : P <= 1 && flow >= BE * 0.995 ? IF + 'we\'ll break even! Everyone who put in money or years of work would be paid back. Most documentaries never get here.'
        : P <= 1 ? IF + 'we\'ll be close to breaking even. Most documentaries never get this far.'
        : sp[2] < DONATED / 2 ? IF + 'we\'ll have made a profit! Less than 4% of indie films do. With philanthropy estimated to fund ' + PCT + ' of our budget, ' + money(sp[2]) + ' of profits would go to our impact campaign.'
        : sp[2] < DONATED ? IF + 'we\'ll outperform most films. With philanthropy estimated to fund ' + PCT + ' of our budget, ' + money(sp[2]) + ' of the ' + money(DONATED) + ' donated would be paid forward to our impact campaign.'
        : sp[2] < IMPACT_CAP - 500 ? IF + 'every dollar of the ' + money(DONATED) + ' donated would be paid forward to our impact campaign, plus another ' + money(sp[2] - DONATED) + '.'
        : flow < CAPE - 5e5 ? IF + 'all ' + money(DONATED) + ' donated would be paid forward to our impact campaign, plus ' + Math.round(RET * 100) + '% more (' + money(IMPACT_CAP - DONATED) + '). That would be a huge success. Thank you to everybody who believes in this project.'
        : IF + 'it would be an unbelievable success. Every gift would be paid forward to our impact campaign, plus ' + Math.round(RET * 100) + '% more, and the creative team and filmmakers would keep earning, so they can go on to make more films.';
      if (q('msg').textContent !== m) q('msg').textContent = m; })(e, fb[3], e - BE, split(fb[3]));
      q('msg').classList.remove('hold'); /* the executive summary shows the final figure right away (Nirvan) */
      drawSvg(st);
    }
    /* the liquid waterfall (Nirvan, Dec 16): compact chambers cascade down to the right, each sized by its money on the
       same scale as the profit sections; a chamber fills to the brim, then spills from its top right pipe into the next */
    var VID = 0, VEND = 0; /* VID: drawing for the Make my video clip */
    var svg = fm.querySelector('.fmsvg'), SVW = 662, SVX = 0, LQ = '#c8bee8', EM = '#ebe7f5', PE = '#ebe7f5', WL = '#cfc8e6', PXM = 27 / 1e6, MINH = 30, FK = 1, CW = 290;
    var BNM = [['Creative team', '50%'], ['Filmmaker equity', Math.round(100 * SPLIT[1]) + '%'], ['Impact campaign', Math.round(100 * SPLIT[2]) + '%'], ['Admin and fees', '5%']];
    var BCOL = ['#8796ca', '#33697f', '#9c8fd6', '#6b6478'], CNM = ['Marketing costs', 'Producer investment', 'Deferred pay'];
    function bh(v) { return MINH + v * PXM * 0.7; } /* every section starts at a readable size and grows as its profit rises */
    function gtube(d, a, f) { var o = '<path d="' + d + '" fill="none" stroke="' + PE + '" stroke-width="12" stroke-linejoin="round"/>';
      if (f - a > 0.002) o += '<path d="' + d + '" pathLength="1" fill="none" stroke="' + LQ + '" stroke-width="12" stroke-linejoin="round" stroke-linecap="' + (a > 0.001 ? 'butt' : 'round') + '" stroke-dasharray="0 ' + a.toFixed(4) + ' ' + (f - a).toFixed(4) + ' 2"/>';
      return o; }
    function mixc(a, b, k) { var p = function (h, i) { return parseInt(h.slice(1 + 2 * i, 3 + 2 * i), 16); }, r = '#'; for (var i = 0; i < 3; i++) r += ('0' + Math.round(p(a, i) * (1 - k) + p(b, i) * k).toString(16)).slice(-2); return r; }
    function rc(x, y, w, h, c, extra) { return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + Math.max(0, w).toFixed(1) + '" height="' + Math.max(0, h).toFixed(1) + '" fill="' + c + '"' + (extra || '') + '/>'; }
    function tx(x, y, s, size, extra) { return '<text x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" font-size="' + (size * FK).toFixed(1) + '"' + (extra || '') + '>' + s + '</text>'; }
    /* a small rounded fillet filling the corner where a pipe meets a wall: corner (x,y), pipe side sx, wall side sy */
    function fil(x, y, sx, sy, col) { var r = 4; return '<path d="M' + x + ',' + y + ' L' + x + ',' + (y + sy * r) + ' Q' + (x + sx * r) + ',' + (y + sy * r) + ' ' + (x + sx * r) + ',' + y + ' Z" fill="' + col + '"/>'; }
    /* thick, lava-like liquid: while filling, a slow soft mound forms where the pour lands and settles flat when full */
    var BURST = 0, RM = matchMedia('(prefers-reduced-motion: reduce)'), OUTS = [0, 0, 0], FULLT = [0, 0, 0, 0];
    function liq(x, w, yb, sy, src, k, col) { var t = performance.now() / 1000, d = 'M' + x + ',' + yb, px, n = Math.max(2, Math.round(w / 4));
      if (RM.matches) k = 0; k = k * Math.min(1, (yb - sy) / 8);
      for (var i = 0; i <= n; i++) { px = x + w * i / n; var r = (px - src) / 14, yv = sy - k * (3.4 * Math.exp(-r * r) + 1.1 * Math.sin(px / 11 - t * 1.6) * Math.exp(-Math.abs(px - src) / 45)); d += ' L' + px.toFixed(1) + ',' + Math.min(yb, yv).toFixed(1); }
      return '<path d="' + d + ' L' + (x + w) + ',' + yb + ' Z" fill="' + col + '"/>'; }
    /* little explainers: hover (after a short pause), tap or Tab onto the tank or a chamber */
    var TIPS = ['From sales, streaming, rentals, screenings and more.', 'Marketing, distribution, admin and fees, paid first, off the top.', 'Pays back the producer investment in the film.', 'Pay the team deferred, and sweat equity, over 13+ years of work.', 'Splits the profit: 50% creative team, 26% filmmaker equity, 24% impact campaign.'];
    var hot = TIPS.map(function (t, i) { var b = document.createElement('button'); b.type = 'button'; b.className = 'fmhs'; b.setAttribute('aria-label', ['Projected film earnings', 'Marketing costs', 'Producer investment', 'Deferred pay', 'Profit split'][i] + ': ' + t); fm.appendChild(b); return b; });
    var tip = document.createElement('div'); tip.className = 'fmtip'; tip.setAttribute('role', 'tooltip'); fm.appendChild(tip);
    var tipT = 0, tipOn = -1, hotKey = '';
    function tipShow(i) { clearTimeout(tipT); tipOn = i; if (i < 0) { tip.classList.remove('on'); return; } var b = hot[i]; tip.textContent = String(TIPS[i]).replace('26% filmmaker', Math.round(100 * SPLIT[1]) + '% filmmaker').replace('24% impact', Math.round(100 * SPLIT[2]) + '% impact'); var W = fm.clientWidth, L, T; /* open in empty space beside the shape, never over the cascade */
      if (i === 0) { L = b.offsetLeft + b.offsetWidth + 16; T = b.offsetTop + 8; } else if (i === 4) { L = b.offsetLeft - 236; T = b.offsetTop - 96; } else { L = b.offsetLeft - 236; T = b.offsetTop; }
      if (i > 0 && i < 4 && L < 0) { L = b.offsetLeft + b.offsetWidth + 28; T = b.offsetTop - 8; } /* no room on the left: open to the right of the chamber, above the next one */
      if (L < 0 || L + 220 > W) { L = Math.max(0, Math.min(W - 220, b.offsetLeft + b.offsetWidth / 2 - 110)); T = b.offsetTop + b.offsetHeight + 6; }
      tip.style.left = L + 'px'; tip.style.top = T + 'px'; tip.classList.add('on'); }
    hot.forEach(function (b, i) {
      b.addEventListener('mouseenter', function () { clearTimeout(tipT); tipT = setTimeout(function () { tipShow(i); }, 700); });
      b.addEventListener('mouseleave', function () { tipShow(-1); });
      b.addEventListener('focus', function () { tipShow(i); }); b.addEventListener('blur', function () { tipShow(-1); });
      b.addEventListener('click', function () { if (i === 4) { tipShow(-1); var pc = root.querySelector('.piecard'); if (pc) pc.scrollIntoView({ behavior: RM.matches ? 'auto' : 'smooth', block: 'start' }); return; } tipShow(tipOn === i ? -1 : i); }); }); /* the profit split takes you up to step 2 (Nirvan) */
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && tipOn >= 0) tipShow(-1); });
    /* hover the earnings tank or any adjustable chamber and a slim slider appears along its bottom edge; it drives the same numbers as the main sliders */
    var MS = [sl, root.querySelector('#fmv1'), root.querySelector('#fmv2'), root.querySelector('#fmv3')], MN = ['Projected film earnings', 'Marketing costs', 'Producer investment', 'Deferred pay'], mt = [0, 0, 0, 0],
      minis = MS.map(function (src, i) { var m = document.createElement('input'); m.type = 'range'; m.className = 'fmmini'; m.tabIndex = -1; m.setAttribute('aria-label', MN[i]); fm.appendChild(m);
      m.addEventListener('input', function () { if (!src) return; src.value = m.value; src.dispatchEvent(new Event('input', { bubbles: true })); });
      m.addEventListener('mouseenter', function () { hov(i, true); }); m.addEventListener('mouseleave', function () { hov(i, false); });
      return m; });
    function hov(i, on) { if (!MS[i]) return; clearTimeout(mt[i]); if (on) { syncMini(); minis[i].classList.add('on'); } else mt[i] = setTimeout(function () { minis[i].classList.remove('on'); }, 400); }
    function syncMini() { MS.forEach(function (src, i) { if (!src) return; var m = minis[i]; m.min = src.min; m.max = src.max; m.step = src.step; if (document.activeElement !== m) m.value = src.value; }); }
    [0, 1, 2, 3].forEach(function (i) { hot[i].addEventListener('mouseenter', function () { hov(i, true); }); hot[i].addEventListener('mouseleave', function () { hov(i, false); }); hot[i].addEventListener('click', function () { hov(i, true); }); });
    document.addEventListener('pointerdown', function (e) { minis.forEach(function (m, i) { if (e.target !== m && e.target !== hot[i]) m.classList.remove('on'); }); });
    function placeHot(R, vw, vh) { var sr = svg.getBoundingClientRect(), fr = fm.getBoundingClientRect(), k = sr.width / vw, key = vw + ',' + Math.round(sr.width) + ',' + Math.round(sr.left - fr.left) + ',' + R.map(function (r) { return Math.round(r[1]); }).join();
      if (key === hotKey || !sr.width) return; hotKey = key;
      R.forEach(function (r, i) { var s = hot[i].style; s.left = (sr.left - fr.left + r[0] * k) + 'px'; s.top = (sr.top - fr.top + r[1] * k) + 'px'; s.width = r[2] * k + 'px'; s.height = r[3] * k + 'px';
        if (i < 4 && minis && minis[i]) { var ms = minis[i].style; ms.left = (sr.left - fr.left + r[0] * k + 12) + 'px'; ms.width = Math.max(40, r[2] * k - 24) + 'px'; ms.top = (sr.top - fr.top + (r[1] + r[3]) * k - 11) + 'px'; } /* sits along the bottom edge, under the words */ }); }
    function rp(x, y, w, h, r, sq) { return 'M' + (x + r) + ',' + y + ' H' + (sq ? x + w : x + w - r) + (sq ? '' : ' Q' + (x + w) + ',' + y + ' ' + (x + w) + ',' + (y + r)) + ' V' + (y + h - r) + ' Q' + (x + w) + ',' + (y + h) + ' ' + (x + w - r) + ',' + (y + h) + ' H' + (x + r) + ' Q' + x + ',' + (y + h) + ' ' + x + ',' + (y + h - r) + ' V' + (y + r) + ' Q' + x + ',' + y + ' ' + (x + r) + ',' + y + ' Z'; }
    function drawSvg(st) {
      if (!svg) return;
      var ph = !VID && innerWidth <= 600, NK = ph ? 1.3 / 1.6 : 1; FK = ph ? 1.6 : 1; MINH = VID ? 72 : ph ? 44 : 40; CW = ph ? 420 : 330; /* bigger words on phones */
      var seal = !!st.seal, b = pour(seal ? st.e || 0 : st.flow), /* slider: chambers show their projected fill and paid amounts (Nirvan); profit stays in the bands' own projection */ P = seal ? 0 : b[3], sp = split(P), mx = split(PMAX + 1e6), dr = seal ? 0 : st.dr || 0, run = !st.done, pipe = seal ? [0, 0, 0, 0] : st.pipe; /* sealed: only the earnings tank holds money until Play */
      var d0 = Math.min(1, Math.max(0, dr / 0.52)); var now = performance.now(), S = run && st.sim ? st.sim : null; if (S) { b = S.b; P = b[3]; sp = S.bp; pipe = S.ph; }
      var CWD = VID ? 192 : ph ? 130 : 126, /* wider so "Producer investment" has side margins (Nirvan) */ CMIN = VID ? 112 : ph ? 104 : 66, TK = Math.min(1, Math.max(0, (st.a0 || 0) / CAPE)), T = VID ? { x: 8, y: 8, w: 282, h: 190 } : { x: 20, y: 8, w: 210, h: 180 }, C = [], x = ph ? 40 : T.x + T.w - 98, /* desktop: Nirvan's layout board, Dec 17 */ /* phones: the first chamber sits under the left part of the tank, so the cascade is narrower and draws bigger */ y = T.y + T.h + (ph ? 22 : 33), i;
      C.push({ x: 0, y: 0, w: 0, h: 0, hid: 1 }); if (ph) x += 78; /* phones keep the tower to the left of the split */ /* the Marketing chamber is gone: its $200K is inside the budget and never repaid (Nirvan, Dec 17) */ for (i = 1; i < 3; i++) { var h = CMIN + SIZES[i] * PXM; /* the chamber grows with its amount, on the same money-to-size scale */ C.push({ x: x, y: y, w: CWD, h: h }); y = y + h + (VID ? 58 : ph ? 34 : 35); x += VID ? 154 : ph ? 78 : 88; /* phones: chambers step in less so the whole cascade draws bigger, with more room between them (Nirvan) */ /* wide enough for the label under the amount; the down-pipe lands 16px inside the next chamber */ }
      var tw = Math.round(VID ? 262 + 20 * Math.sqrt(TK) : 160 + 50 * Math.sqrt(TK)), th = Math.round(ph ? 150 + 30 * Math.sqrt(TK) : (VID ? 150 + 40 * Math.sqrt(TK) : 118 + 62 * Math.sqrt(TK))); T = { x: ph ? 4 : T.x + T.w - tw, y: T.y + T.h - th, w: tw, h: th }; /* the earnings tank grows with the amount, up to a maximum */
      var D = C[2], TX = D.x + D.w + 22, UP = !ph, DR0 = VID ? 46 : UP ? 40 : 38, BW = VID ? 120 : UP ? 104 : 78, CXL = TX + DR0 + 8, B0 = ph ? 214 : CXL + 16, B1 = B0 + BW, CL = UP ? CXL : 4, VBW = UP ? B1 + (VID ? 236 : 190) : TX + 56, /* desktop: the profit tower stands to the right of a bigger split, labels on its right (Nirvan's layout board) */ /* desktop tower sits under Producer investment, so its pipes are short (Nirvan) */ /* desktop: the tower stands on the left under Marketing costs and grows upward (Nirvan) */ RX = { 0: B1 + 18, 1: B1 + 32, 2: B1 + 46 }, /* the tower sits under the earnings tank, leaving room for the split pipes */ LX = [B1 + 10, B1 + 24, B1 + 38, TX]; /* lanes out of the splitter, one per share, nearest lane feeds the top band */
      var ORD = [0, 1, 2], maxS = 0; ORD.forEach(function (n) { maxS += bh(mx[n]); });
      var top0 = D.y + D.h + (VID ? 150 : UP ? 115 : 54), base, ay, H; /* desktop: the split sits well below Deferred pay, with the tall tower beside it (Nirvan's board) */ /* the profit card sits right under Deferred pay; its stack grows downward as profit grows (Nirvan) */
            var lv = [0, 1, 2].map(function (j) { return SIZES[j] ? Math.min(1, b[j] / SIZES[j]) : 1; });
      /* after the pour, the connecting pipes drain down and every chamber settles just below its outlet; a chamber that will not fill never rises into its outlet */
      var dd = seal ? 1 : Math.min(1, Math.max(0, (dr - 0.15) / 0.85)), fin = pour(st.e || st.flow);
      lv = lv.map(function (v, j) { var thr = 1 - 13 / C[j].h, will = fin[j] >= SIZES[j] - 1; if (!will) return v * thr; /* same scale as during Play, so a part-filled chamber never jumps when the animation ends (Nirvan, Dec 18) */ return v - Math.max(0, v - thr) * dd; });
      if (S) lv = [0, 1, 2].map(function (j) { var thr = 1 - 13 / C[j].h; return thr * (SIZES[j] ? Math.min(1, S.L[j] / SIZES[j]) : 1) + (S.L[j] >= SIZES[j] - 1 ? 13 / C[j].h * Math.min(1, S.ex[j] / S.xs) : 0); }); /* while it spills, the surface rises just enough to meet the layer running out along the bottom of the pipe */ /* level rises a little above the outlet while it spills, then drains back to the outlet line */
      var LN = { 2: 0, 1: 1, 0: 2, 3: 3 }; /* band -> lane */
      var o = '<defs>' + [0, 1, 2, 3].map(function (n) { return '<linearGradient id="fmg' + n + '" gradientUnits="userSpaceOnUse" x1="' + B1 + '" y1="0" x2="' + (LX[LN[n]] + 5) + '" y2="0"><stop offset="0" stop-color="' + BCOL[n] + '"/><stop offset="1" stop-color="' + LQ + '"/></linearGradient>'; }).join('') + '</defs>';
      /* profit card: the stack starts at $0 per section and grows upward with its pipes */
      var PJ = seal ? pour(st.e || 0)[3] : P, fsp = seal ? split(PJ) : run && st.e ? split(pour(st.e)[3]) : sp, /* sealed (slider): bands show the projected split right away; on Play they count up from $0 */ bands = [], yy = top0 + 48; ORD.forEach(function (n) { yy += bh(fsp[n]); }); var kS = UP ? Math.min(2.8, 640 / Math.max(1, maxS - 3 * MINH)) : 1; /* desktop: a tall tower (Nirvan's board) */ /* only the growing part is scaled, so even small sections keep room for their words */ if (UP) { var hM = [0, 1, 2].map(function (n) { return MINH + (bh(fsp[n]) - MINH) * kS; }), /* placed by its own size, so the tower always sits right beside the split */ cy0 = top0 - 8, eA = function (a) { return cy0 + (DR0 - 2) * Math.sin(a * Math.PI / 180); }; /* the tower's top sits just under Deferred pay; it only moves down if a section's middle would sit above the point its pipe leaves the split (never upward; Nirvan) */ var st0 = Math.max(D.y + D.h + 52, eA(-14) - hM[2] / 2, eA(58) + 14 - hM[2] - hM[1] / 2, eA(100) + 14 - hM[2] - hM[1] - hM[0] / 2); yy = st0 + hM[0] + hM[1] + hM[2]; } /* the stack stands low, its tallest top still below the split, so every pipe drops and then runs level straight into its own section (Nirvan) */ base = yy; ay = base - 5; H = UP ? base + 26 : base + 20; var LY = { 2: base + 28, 1: base + 42, 0: base + 56 }; /* the tallest tower still fits under Marketing costs */ svg.setAttribute('viewBox', '0 0 ' + VBW + ' ' + Math.round(H)); (function () { var ctr = root.querySelector('.fmctr'), ctl = root.querySelector('.fmctl'), side = root.querySelector('.fmside'), lv = root.querySelector('.fmlive'); if (!ctr || !ctl || !side || !lv || VID) return; if (UP) { /* draft (Nirvan, Dec 20): slider sits just right of the earnings tank, Play in the white space below it, the report moves to the top of the right column */ if (ctr.parentNode !== fm) fm.appendChild(ctr); if (lv.parentNode !== fm) fm.appendChild(lv); ctr.classList.add('fmbeside'); lv.classList.add('fmfree'); ctr.style.marginTop = ''; var r = svg.getBoundingClientRect(), fr = fm.getBoundingClientRect(), k = r.width / VBW; if (!k) return; var tR = r.left - fr.left + (T.x + T.w) * k, cy = r.top - fr.top + (T.y + T.h / 2) * k, cl = tR + 40, cw = Math.max(200, fr.width - cl - 8); ctr.style.left = cl.toFixed(1) + 'px'; ctr.style.width = cw.toFixed(1) + 'px'; ctr.style.top = '0px'; var tr = ctr.querySelector('.fmtrack'), ty = tr ? tr.getBoundingClientRect().top - ctr.getBoundingClientRect().top + tr.offsetHeight / 2 : 0; var ct = Math.max(0, cy - ty); ctr.style.top = ct.toFixed(1) + 'px'; /* never rides up into the intro on narrow screens */ var cb = ct + ctr.offsetHeight, p4 = fm.querySelector('.fm4'), pt = p4 ? p4.getBoundingClientRect().top - fr.top : cb + 120, lh = lv.offsetHeight; lv.style.left = (cl + cw / 2 - lv.offsetWidth / 2).toFixed(1) + 'px'; lv.style.top = Math.max(cb + 20 + lh / 2, Math.min((cb + pt) / 2, pt - 12 - lh / 2)).toFixed(1) + 'px'; } else { ctr.classList.remove('fmbeside'); ctr.style.left = ctr.style.top = ctr.style.width = ''; if (ctr.parentNode !== ctl) ctl.appendChild(ctr); if (lv.parentNode !== fm) fm.appendChild(lv); /* phones: Play sits in the white space right of the tank (Nirvan, Dec 19) */ lv.classList.remove('fmfree'); lv.style.left = lv.style.top = ''; ctr.style.marginTop = ''; } })(); /* desktop: the slider and Play sit just right of the earnings tank (Nirvan, Dec 17) */ (function () { var lv = fm.querySelector('.fmlive'); if (!lv || lv.closest('.fmctr') || lv.classList.contains('fmfree')) return; var r = svg.getBoundingClientRect(), fr = fm.getBoundingClientRect(), k = r.width / VBW; if (!k) return; lv.style.left = Math.max(r.left - fr.left + (T.x + T.w + 18) * k, r.left - fr.left + (T.x + T.w + VBW) / 2 * k - lv.offsetWidth / 2).toFixed(1) + 'px'; lv.style.top = (r.top - fr.top + (T.y + T.h / 2) * k).toFixed(1) + 'px'; })(); /* Play sits in the white space just right of the earnings tank (Nirvan) */ ORD.forEach(function (n) { var hh = MINH + (bh(fsp[n]) - MINH) * kS; bands.push({ n: n, top: yy - hh, h: hh }); yy -= hh; });
      var capd = fsp[2] >= IMPACT_CAP - 500, iop = 1, ivc = !capd ? 0 : seal ? 1 : S ? (S.off[2] < 0 ? 0 : Math.min(1, Math.max(0, (S.t - S.off[2]) / 0.5))) : run ? 0 : 1, /* once donors are repaid +25%, a valve turns and shuts the impact pipe; the pipe stays (Nirvan, Dec 18) */ rpd = capd && (seal || !run || sp[2] >= IMPACT_CAP - 500); /* once donors are repaid +25%, the impact pipe is taken away and the rest goes to the creative team and filmmaker equity */
      var top = top0, DR = DR0, DCX = TX, DCY = top - 8, /* centred on the pipe from Deferred pay */ SY = DCY; var IX = DCX - DR - 10, IY = DCY - 22; /* leaves from the middle of the impact slice, not the seam with filmmaker equity (Nirvan) */ /* impact pipe pokes out of the donut a little, then turns down beside the other two (Nirvan) */ CW = TX + 50 - CL;
      var ctop = UP ? yy - 48 : top; /* yy is the top of the stack */
      o += '<rect x="' + CL + '" y="' + ctop.toFixed(1) + '" width="' + (UP ? VBW - 4 - CL : CW) + '" height="' + (base + 16 - ctop).toFixed(1) + '" rx="10" fill="#f6f3fc"/>'; /* on desktop the card hugs the tower; the split pipes run outside it */
      var HX = 0; if (UP) { var hs = VID ? 24 : 19, hw = 15 * hs * 0.52; /* fixed: widest amount ($00.00M), so "Profit split" never moves as the number changes (Nirvan) */ /* desktop: the amount sits right after "Profits", and the label column gets its own heading (Nirvan) */
        o += tx(B0, ctop + 29, 'Profits<tspan dx="' + (hs * 0.4).toFixed(1) + '" style="font-variant-numeric:tabular-nums">' + money(PJ) + '</tspan>', hs, ' font-weight="700" fill="#6152a0"') + tx(HX = Math.max(B1 + 12, B0 + hw + 16), ctop + 29, 'Profit split', hs, ' font-weight="700" fill="#6152a0"'); }
      else o += tx(B0 - 8, ctop + 29, 'Profits', 16, ' font-weight="700" fill="#6152a0" text-anchor="end"') + tx(B0 + BW + 4, ctop + 29, money(PJ), 16, ' font-weight="700" text-anchor="end" fill="#6152a0" style="font-variant-numeric:tabular-nums"'); /* "Profits" and the M both stay put; only the digits move (Nirvan) */ /* centred over the band amounts, one colour */
      /* the stack has soft corners like the chambers; bottom right stays square where the admin pipe joins flush */
      var sr = 7, st0 = yy;
      o += '<clipPath id="fmcs"><path d="M' + (B0 + sr) + ',' + st0 + ' H' + (B1 - sr) + ' Q' + B1 + ',' + st0 + ' ' + B1 + ',' + (st0 + sr) + ' V' + (base - sr) + ' Q' + B1 + ',' + base + ' ' + (B1 - sr) + ',' + base + ' H' + (B0 + sr) + ' Q' + B0 + ',' + base + ' ' + B0 + ',' + (base - sr) + ' V' + (st0 + sr) + ' Q' + B0 + ',' + st0 + ' ' + (B0 + sr) + ',' + st0 + ' Z"/></clipPath>';
      /* the bands are layers of one liquid: each fills from its pipe; once full, the line between it and the layer above ripples and settles */
      o += '<g clip-path="url(#fmcs)">' + bands.slice().reverse().map(function (g, k) { var lf = fsp[g.n] > 0 ? (seal ? 1 : Math.min(1, sp[g.n] / fsp[g.n])) : 0, /* slider: profit sections show their colour at the projected size; Play clears them and they refill */ sy = g.top + g.h * (1 - lf), ex = 0, yb = g.top + g.h, wv = 0; /* each section is its own solid box: its floor never moves and a full one stays still (Nirvan) */
        
        g.lf = lf;
        return '<clipPath id="fmcb' + g.n + '"><rect x="' + B0 + '" y="' + (g.top - ex).toFixed(1) + '" width="' + BW + '" height="' + (g.h + ex).toFixed(1) + '"/></clipPath>' + rc(B0, g.top, BW, g.h, mixc(BCOL[g.n], '#ffffff', 0.62)) + (lf > 0 ? '<g clip-path="url(#fmcb' + g.n + ')">' + (lf < 1 && run ? liq(B0, BW, yb, sy, UP ? B0 : B1, 1, BCOL[g.n]) : wv ? liq(B0, BW, yb, sy, UP ? B0 : B1, wv, BCOL[g.n]) : rc(B0, sy, BW, yb - sy, BCOL[g.n])) + '</g>' : ''); }).join('') + '</g>';
      /* each share's liquid visibly pours in: it leaves its pipe at the side of the section, curls down the inside wall and lands in the rising pool (Nirvan) */
      bands.forEach(function (g) { var my = g.top + g.h / 2, nm = BNM[g.n];
        o += tx(B0 + BW / 2 + (VID ? 36 : UP ? 30 : 24), my + 5 * NK * FK, money(seal ? fsp[g.n] : sp[g.n]), VID ? 21 : (UP ? 17 : 14) * NK, ' font-weight="700" fill="' + (g.lf < 0.5 ? '#3a3245' : '#fff') + '" text-anchor="end" style="font-variant-numeric:tabular-nums"');
        /* the category, then its share on its own line ("24% of profits"); once the impact share is complete it says so in words (Nirvan) */
        var fs = VID ? 19 : UP ? 15 : 13, f2 = fs - 2, lh = (fs + 3) * FK, L2 = g.n === 2 && rpd ? [money(DONATED) + ' in gifts paid', 'forward in full,', 'plus 25% more'] : ['gets ' + nm[1] + ' of profits'], y1 = my - (L2.length * lh) / 2 + 4.5 * FK, ax = UP ? HX : B0 - 10, an = UP ? '' : ' text-anchor="end"';
        g.bt = y1 - fs * FK; g.bb = y1 + lh * L2.length + 3 * FK; /* the text block, so a divider never crosses it */
        o += tx(ax, y1, nm[0], fs, ' fill="' + (g.n === 2 ? '#6152a0' : '#1b1526') + '"' + an);
        L2.forEach(function (ln, i) { o += tx(ax, y1 + lh * (i + 1), ln, f2, ' fill="#5b6478"' + an); }); });
      /* a thin divider between the rows, lined up under "Profit split" (Nirvan); left out where a long label would cross it */
      bands.forEach(function (g) { if (g.top <= yy + 1 || (g.n === 2 && !iop)) return; if (bands.some(function (h) { return h.bt != null && (g.n !== 2 || iop) && h.bt < g.top + 2 && h.bb > g.top - 2; })) return;
        o += '<line x1="' + (UP ? HX : CL + 12) + '" x2="' + (UP ? VBW - 20 : B0 - 8) + '" y1="' + g.top.toFixed(1) + '" y2="' + g.top.toFixed(1) + '" stroke="#d9d3ec" stroke-width="1"/>'; });
      /* earnings tank: its tap drains from the bottom straight into the top of the first chamber */
      var c0 = C[1], lo = Math.max(T.x, c0.x), hi = Math.min(T.x + T.w, c0.x + c0.w), VX = hi - 16;
      o += S ? gtube('M' + VX + ',' + (T.y + T.h) + ' V' + c0.y, S.pt[1], S.ph[1]) : gtube('M' + VX + ',' + (T.y + T.h) + ' V' + c0.y, d0, Math.max(d0, pipe[1])); /* the tank pours straight into Producer investment */
      var tp = rp(T.x, T.y, T.w, T.h, 8);
      o += '<clipPath id="fmct"><path d="' + tp + '"/></clipPath><path d="' + tp + '" fill="#f6f3fc" stroke="' + WL + '"/><g clip-path="url(#fmct)">' + rc(T.x, T.y + T.h - T.h * Math.min(1, st.f1), T.w, T.h * Math.min(1, st.f1), LQ) + '</g><path d="' + tp + '" fill="none" stroke="' + WL + '"/>';
      /* the drain valve under the tank: closed (flat) until Play turns it open (upright) */
      var vo = run ? (st.vo == null ? 1 : st.vo) : 0, vy = T.y + T.h + 9, va = 90 * vo;
      var VALVE = '<g transform="rotate(' + va.toFixed(1) + ' ' + VX + ' ' + vy + ')"><rect x="' + (VX - 8) + '" y="' + (vy - 2.5) + '" width="16" height="5" rx="2.5" fill="#6152a0"/></g><circle cx="' + VX + '" cy="' + vy + '" r="3" fill="#6152a0"/>'; /* drawn after the pipe joints so nothing clips its top (Nirvan) */
      /* while a full chamber pours out, its surface dips a little toward the outlet; when the outflow stops it eases flat */
      var sk = [0, 1, 2].map(function (j) { var act = run && lv[j] >= 1 && pipe[j + 1] > 0 && (j < 2 ? lv[j + 1] < 1 : !!st.e && P < pour(st.e)[3] - 1);
        if (act) { OUTS[j] = now; return -0.8; } var a = now - OUTS[j]; if (!run && !st.dr) OUTS[j] = 0; return OUTS[j] && a < 750 ? -0.8 * Math.pow(1 - a / 750, 2) : 0; });
      /* once the level reaches the outlet opening, thick liquid starts pushing out into the pipe while the chamber keeps filling */
      var pv = C.map(function (c, j) { var thr = 1 - 12 / c.h; if (dd > 0) return pipe[j + 1] > 0 ? 1 : 0; return lv[j] >= 1 ? 0.45 + 0.55 * pipe[j + 1] : lv[j] > thr ? 0.45 * Math.pow((lv[j] - thr) / (1 - thr), 1.4) : 0; });
      if (S) pv = S.ph.slice(1, 4);
      /* in a Play: the first liquid lands, pools around where it hits and spreads across the floor; while liquid pours in the surface
         heaves under the stream; when the inflow stops it keeps waving like thick lava for a moment, then comes to rest */
      var SURF = [0, 0, 0];
      function cliq(c, j) { var src = j > 1 ? C[j - 1].x + CWD + 22 : VX, yb = c.y + c.h, A = lv[j] * c.h * c.w, ag = S.t - S.first[j], u = Math.min(1, Math.max(0, ag / 0.45, lv[j] / 0.35)) /* a quick pool: once a third full it is a level */, since = S.t - S.lastIn[j], k = since < 0.06 ? 1 : Math.max(0, 1 - since / 1.4); k = k * k;
        if (u < 1 && !RM.matches) { var e1 = 1 - Math.pow(1 - Math.min(1, u / 0.6), 3), W = 16 + (c.w * 1.8 - 16) * e1, m = Math.max(0, (u - 0.6) / 0.4), H = Math.min(c.h * 0.9, 2 * A / W), d = 'M' + c.x + ',' + yb, n = 28, top = yb;
          for (var i = 0; i <= n; i++) { var px = c.x + c.w * i / n, r = Math.abs(px - src) / (W / 2), bump = r < 1 ? H * (0.5 + 0.5 * Math.cos(Math.PI * r)) : 0, yy = yb - ((1 - m) * bump + m * A / c.w); top = Math.min(top, yy); d += ' L' + px.toFixed(1) + ',' + yy.toFixed(1); }
          SURF[j] = top; return '<path d="' + d + ' L' + (c.x + c.w) + ',' + yb + ' Z" fill="' + LQ + '"/>'; }
        SURF[j] = yb - c.h * lv[j]; return k > 0.01 ? liq(c.x, c.w, yb, yb - c.h * lv[j], src, k, LQ) : rc(c.x, yb - c.h * lv[j], c.w, c.h * lv[j], LQ); }
      /* chambers fill from the bottom; connector pipes stay full once money has passed through them */
      C.forEach(function (c, j) { if (c.hid) return; var pth = rp(c.x, c.y, c.w, +c.h.toFixed(1), 6, true);
        o += '<clipPath id="fmcc' + j + '"><path d="' + pth + '"/></clipPath><path d="' + pth + '" fill="#f3f0fa" stroke="' + WL + '" stroke-width="1.5"/><g clip-path="url(#fmcc' + j + ')">' + (S && lv[j] > 0 ? cliq(c, j) : run && lv[j] > 0 && lv[j] < 1 ? liq(c.x, c.w, c.y + c.h, c.y + c.h - c.h * lv[j], j > 1 ? C[j - 1].x + CWD + 22 : VX, 1, LQ) : sk[j] ? liq(c.x, c.w, c.y + c.h, c.y, c.x + c.w, sk[j], LQ) : rc(c.x, c.y + c.h - c.h * lv[j], c.w, c.h * lv[j], LQ)) + '</g><path d="' + pth + '" fill="none" stroke="' + WL + '" stroke-width="1.5"/>' + '<line x1="' + (c.x + 6) + '" x2="' + (c.x + c.w - 6) + '" y1="' + (c.y + 13) + '" y2="' + (c.y + 13) + '" stroke="#8f82cf" stroke-opacity=".6" stroke-dasharray="4 3"/>'; }); /* dashed line: the outlet level, where the liquid settles once nothing more can spill over */
      C.forEach(function (c, j) { if (c.hid) return; var ox = c.x + c.w, y0 = c.y + 6, dx = j < 2 ? ox + 22 : TX, end = 'V' + (j < 2 ? C[j + 1].y : SY);
        if (S) { /* a spill, not a full pipe: a layer along the bottom of the outlet with air above it, running down the drop as a stream that only fills the pipe when the chamber spills hard */
          var w = 4 + 8 * S.fr[j], yb2 = y0 + (12 - w) / 2, xr = dx - (12 - w) / 2, a1 = S.pt[j + 1], f1 = S.ph[j + 1], pl = 'M' + ox + ',' + yb2 + ' H' + (xr - 8) + ' Q' + xr + ',' + yb2 + ' ' + xr + ',' + (yb2 + 8) + ' ' + end;
          o += '<path d="M' + ox + ',' + y0 + ' H' + (dx - 8) + ' Q' + dx + ',' + y0 + ' ' + dx + ',' + (y0 + 8) + ' ' + end + '" fill="none" stroke="' + PE + '" stroke-width="12" stroke-linejoin="round"/>';
          if (f1 - a1 > 0.002) o += '<path d="' + pl + '" pathLength="1" fill="none" stroke="' + LQ + '" stroke-width="' + w.toFixed(1) + '" stroke-linejoin="round" stroke-linecap="' + (a1 > 0.001 ? 'butt' : 'round') + '" stroke-dasharray="0 ' + a1.toFixed(4) + ' ' + (f1 - a1).toFixed(4) + ' 2"/>';
          return; }
        o += gtube('M' + ox + ',' + y0 + ' H' + (dx - 8) + ' Q' + dx + ',' + y0 + ' ' + dx + ',' + (y0 + 8) + ' ' + end, dd, run ? pv[j] : pipe[j + 1]); });
      var on = P > 0 && pipe[3] >= 1;
      /* the splitter: everything above it is paid back; here profit is divided into one stream per share */
      var SH = 0, slv = run ? Math.min(1, pipe[3] * 1.2) * (1 - dd) : (P > 0 && pipe[3] > 0 && !dd ? 1 : 0);
      /* three pipes, each leaving from its own slice of the donut: impact from the left (top-left slice) down into the top of its band;
         filmmaker equity from the lower-left slice and creative team from the lower-right (50%) side, each turning into its band */
      var SPO = ''; bands.forEach(function (g) { var my = g.top + g.h / 2, lx = g.n === 1 ? DCX - 14 : DCX + 14, d = g.n === 2 ? 'M' + DCX + ',' + IY + ' H' + (IX + 7) + ' Q' + IX + ',' + IY + ' ' + IX + ',' + (IY + 7) + ' V' + (my - 7) + ' Q' + IX + ',' + my + ' ' + (IX - 7) + ',' + my + ' H' + B1 : 'M' + lx + ',' + DCY + ' V' + (my - 7) + ' Q' + lx + ',' + my + ' ' + (lx - 7) + ',' + my + ' H' + B1; if (UP) { /* impact leaves the left side of the split, the other two leave its bottom; each takes a short drop and runs level into the middle of its own section: never upward (Nirvan) */ var r = 7, dy; if (g.n === 2) { var EY = DCY - 20, ex = DCX - Math.sqrt(DR * DR - 400) + 2, cx = IX; dy = my - EY; r = Math.min(7, Math.max(0, dy / 2)); d = dy < 1.5 ? 'M' + ex + ',' + my + ' H' + B1 : 'M' + ex + ',' + EY + ' H' + (cx + r) + ' Q' + cx + ',' + EY + ' ' + cx + ',' + (EY + r) + ' V' + (my - r) + ' Q' + cx + ',' + my + ' ' + (cx - r) + ',' + my + ' H' + B1; } else { var sx0 = g.n === 1 ? DCX - 14 : DCX + 14, sy0 = DCY + 35; d = 'M' + sx0 + ',' + sy0 + ' V' + (my - r) + ' Q' + sx0 + ',' + my + ' ' + (sx0 - r) + ',' + my + ' H' + B1; } var ang = (g.n === 2 ? -14 : g.n === 1 ? 58 : 100) * Math.PI / 180, ex2 = DCX + (DR - 2) * Math.cos(ang), ey2 = DCY + (DR - 2) * Math.sin(ang); dy = my - ey2; g.ix = DCX + (DR - 9) * Math.cos(ang); g.iy = DCY + (DR - 9) * Math.sin(ang); /* Nirvan's board: impact steps out of the right side just above centre, then curves down; filmmaker and creative drop from the bottom; all bend softly into the side of their own section */ if (g.n === 2) { var cx2 = ex2 + 11; r = Math.min(9, Math.max(0, dy / 2)); d = dy < 2 ? 'M' + ex2 + ',' + my + ' H' + B0 : 'M' + ex2.toFixed(1) + ',' + ey2.toFixed(1) + ' H' + (cx2 - r).toFixed(1) + ' Q' + cx2.toFixed(1) + ',' + ey2.toFixed(1) + ' ' + cx2.toFixed(1) + ',' + (ey2 + r).toFixed(1) + ' V' + (my - r) + ' Q' + cx2.toFixed(1) + ',' + my + ' ' + (cx2 + r).toFixed(1) + ',' + my + ' H' + B0; } else { r = Math.min(18, Math.max(0, dy / 2)); d = 'M' + ex2.toFixed(1) + ',' + ey2.toFixed(1) + ' V' + (my - r) + ' Q' + ex2.toFixed(1) + ',' + my + ' ' + (ex2 + r).toFixed(1) + ',' + my + ' H' + B0; } } g.lx = lx;
        g.my = my; g.cx = g.n === 2 ? (UP && my - (DCY - 20) < 1.5 ? DCX - Math.sqrt(DR * DR - 400) + 2 : IX) : (g.n === 1 ? DCX - 14 : DCX + 14); /* where the pipe turns into its section: its valve sits just before the inlet (Nirvan, Dec 18) */
        var sd = S ? S.pt[S.PI[g.n]] : dd, f = S ? S.ph[S.PI[g.n]] : run ? (pipe[3] >= 1 && st.spp != null ? st.spp : 0) : (P > 0 && pipe[3] > 0 ? 1 : 0);
        var gop = g.n === 2 ? iop : 1; if (!gop) { g.wet = false; return; } if (gop < 1) o += '<g opacity="' + gop.toFixed(2) + '">';
        o += '<path d="' + d + '" fill="none" stroke="' + PE + '" stroke-width="10" stroke-linejoin="round"/>';
        if (f - sd > 0.002) SPO += (gop < 1 ? '<g opacity="' + gop.toFixed(2) + '">' : '') + '<path d="' + (UP && g.ix != null ? 'M' + g.ix.toFixed(1) + ',' + g.iy.toFixed(1) + ' L' + d.slice(1) : d) + '" pathLength="1" fill="none" stroke="' + BCOL[g.n] + '" stroke-width="10" stroke-linecap="' + (sd > 0.001 ? 'butt' : 'round') + '" stroke-dasharray="0 ' + sd.toFixed(4) + ' ' + (f - sd).toFixed(4) + ' 2"/>' + (gop < 1 ? '</g>' : '');
        if (gop < 1) o += '</g>';
        g.wet = f > 0.97 && sd < 0.9; }); if (!UP) o += SPO; /* desktop: the liquid is drawn over the split, so it pours straight out of its own slice (Nirvan) */
      /* inside the splitter the share colours swirl, merge and part, each one leaving through its own outlet */
      function mix() { var t = RM.matches ? 0 : now / 1000, mv = run && dd === 0 ? 1 : 0.25, m = '<filter id="fmbl" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.2"/></filter><g filter="url(#fmbl)" opacity="' + (0.9 * Math.min(1, (slv - 0.3) / 0.4)).toFixed(2) + '">';
        [3, 0, 1, 2].forEach(function (n) { var k = LN[n], lx = LX[k], w1 = Math.sin(t * 2.1 + k * 1.7) * 9 * mv, w2 = Math.cos(t * 1.6 + k * 2.3) * 7 * mv;
          m += '<path d="M' + (TX + w1 * 0.4) + ',' + (SY - 2) + ' C' + (TX - 14 + w1) + ',' + (SY + SH * 0.35) + ' ' + (lx + w2) + ',' + (SY + SH * 0.55) + ' ' + lx + ',' + (SY + SH + 2) + '" fill="none" stroke="' + BCOL[n] + '" stroke-width="9" stroke-linecap="round"/>'; });
        return m + '</g>'; }
      /* the profit split: a small donut in the pie's colours; the stream goes in, and each share leaves from under its own slice */
      var DRM = DR - 9, CIRC = 2 * Math.PI * DRM, acc = 0;
      /* profit pours in at the top of the ring and runs both ways round it at once, lighting each share as it reaches it (Nirvan, Dec 18); on the slider the whole ring lights once there is profit */
      var RF = S ? (S.sz >= 0 ? Math.min(1, Math.max(0, (S.t - S.sz) / RING_T)) : 0) : (P > 0 || fsp[0] + fsp[1] + fsp[2] > 1 ? 1 : 0), RH = RF * CIRC / 2;
      function arcS(a, b, col, w) { return '<circle cx="' + DCX + '" cy="' + DCY + '" r="' + DRM + '" fill="none" stroke="' + col + '" stroke-width="' + w.toFixed(1) + '" stroke-dasharray="' + (b - a).toFixed(2) + ' ' + (CIRC - (b - a)).toFixed(2) + '" stroke-dashoffset="' + (-a).toFixed(2) + '" transform="rotate(-90 ' + DCX + ' ' + DCY + ')"/>'; }
      var RSEG = []; (UP ? [2, 1, 0] : [0, 1, 2]).forEach(function (n) { var L = SPLIT[n] * CIRC; RSEG.push([n, acc, acc + L]); acc += L; });
      RSEG.forEach(function (g) { o += arcS(g[1], g[2], mixc(BCOL[g[0]], '#e6e2f0', 0.62), 18); });
      RSEG.forEach(function (g) { var n = g[0], pw = 0; if (S && S.act[n] >= 0 && !RM.matches) { var on = S.t - S.act[n]; pw = on < 0.4 ? 4 * Math.sin(Math.PI * on / 0.4) : 0; }
        [[0, RH], [CIRC - RH, CIRC]].forEach(function (c) { var x = Math.max(g[1], c[0]), y = Math.min(g[2], c[1]); if (y - x > 0.05) o += arcS(x, y, BCOL[n], 18 + pw); }); });
      if (UP) o += SPO; o += '<circle cx="' + DCX + '" cy="' + DCY + '" r="' + (DR - 18) + '" fill="#fff"/>';
      o += tx(DCX, DCY - 2 * FK * NK, 'Profit', VID ? 13 : (UP ? 11 : 10) * NK, ' text-anchor="middle" fill="#3a3245" font-weight="700"') + tx(DCX, DCY + 10 * FK * NK, 'split', VID ? 13 : (UP ? 11 : 10) * NK, ' text-anchor="middle" fill="#3a3245" font-weight="700"');
      /* an unbroken stream pours from each pipe mouth into the liquid below while that chamber fills */
      function stream(sx, c, j) { var sy = c.y + c.h - 1 - (c.h - 2) * lv[j]; if (S && SURF[j]) sy = SURF[j] + 1; sy = Math.min(sy + 2, c.y + c.h - 3); if (sy <= c.y) return;
        if (!S || RM.matches) { o += rc(sx - 5.5, c.y - 1, 11, sy - c.y + 1, LQ); return; }
        /* thick, gooey: the stream wobbles a little as it falls and swells into a soft, bulging pool where it meets the liquid */
        var t = now / 1000, y0 = c.y - 1, n = Math.max(4, Math.round((sy - y0) / 4)), Lp = [], Rp = [];
        for (var i = 0; i <= n; i++) { var yy = y0 + (sy - y0) * i / n, fl = Math.max(0, (yy - (sy - 12)) / 12), w = 5.2 + 0.7 * Math.sin(yy / 7 - t * 7) + 9 * fl * fl, wb = 0.9 * Math.sin(yy / 11 - t * 5) * (yy - y0) / (sy - y0 + 1);
          Lp.push((sx + wb - w).toFixed(1) + ',' + yy.toFixed(1)); Rp.unshift((sx + wb + w).toFixed(1) + ',' + yy.toFixed(1)); }
        o += '<path d="M' + Lp.join(' L') + ' L' + Rp.join(' L') + ' Z" fill="' + LQ + '"/><ellipse cx="' + sx + '" cy="' + (sy + 1).toFixed(1) + '" rx="' + (13 + 1.6 * Math.sin(t * 6)).toFixed(1) + '" ry="' + (4.2 + 1.1 * Math.sin(t * 8 + 1)).toFixed(1) + '" fill="' + LQ + '"/>'; }
      if (S) { if (S.ph[1] >= 1 && S.pt[1] < 0.999) stream(VX, c0, 1); for (i = 2; i < 3; i++) if (S.ph[i] >= 1 && S.pt[i] < 0.999) stream(C[i - 1].x + CWD + 22, C[i], i); }
      else { if (run && pipe[1] >= 1 && lv[1] < 1 && dr <= 0) stream(VX, c0, 1);
      for (i = 2; i < 3; i++) if (run && pipe[i] >= 1 && lv[i] < 1) stream(C[i - 1].x + CWD + 22, C[i], i); }
      /* seamless joints: no wall line where a pipe meets its chamber */
      o += rc(VX - 6, T.y + T.h - 2, 12, 4, pipe[1] - d0 > 0 || st.f1 > 0.01 ? LQ : EM) + rc(VX - 6, c0.y - 2, 12, 4, (pipe[1] >= 1 && d0 < 1) || lv[1] > 0.97 ? LQ : EM);
      C.forEach(function (c, j) { if (c.hid) return; var ly = Math.max(c.y - 0.75, c.y + c.h - c.h * lv[j]), wet = run ? pv[j] > 0 : pipe[j + 1] > 0 || lv[j] > 0.97;
        if (S) { var pw = 4 + 8 * S.fr[j], pt0 = c.y + 12 - pw; wet = S.ph[j + 1] - S.pt[j + 1] > 0.002 && S.pt[j + 1] < 0.02; ly = pt0; }
        o += rc(c.x + c.w - 2, c.y - 0.75, 4, 12.75, EM) + (wet ? rc(c.x + c.w - 2, ly, 4, c.y + 12 - ly, LQ) : '');
        if (S && wet && !RM.matches) { /* the liquid swells up out of the chamber and rolls over the lip into the pipe: one smooth surface, no hard edge (Nirvan) */
          var ox = c.x + c.w, sy = Math.min(c.y + c.h - c.h * lv[j], c.y + 13), t2 = now / 1000, hy = Math.min(sy, pt0) - 1.2 - 0.6 * Math.sin(t2 * 6 + j), x0 = ox - 30;
          o += '<path d="M' + x0 + ',' + (sy + 4).toFixed(1) + ' L' + x0 + ',' + sy.toFixed(1) + ' C' + (ox - 16) + ',' + sy.toFixed(1) + ' ' + (ox - 12) + ',' + hy.toFixed(1) + ' ' + (ox - 4) + ',' + hy.toFixed(1) + ' C' + (ox + 1) + ',' + hy.toFixed(1) + ' ' + (ox + 3) + ',' + pt0.toFixed(1) + ' ' + (ox + 8) + ',' + pt0.toFixed(1) + ' V' + (c.y + 12) + ' H' + (ox - 0.75) + ' V' + (sy + 4).toFixed(1) + ' Z" fill="' + LQ + '"/>'; }
        if (j < 2) o += rc(c.x + c.w + 16, C[j + 1].y - 2, 12, 4, pipe[j + 1] >= 1 && dd < 1 ? LQ : EM); }); /* the inlet joint stays pale once its pipe has drained (no dark 'clasp', Nirvan) */
      /* rounded joints: no hard square corner where a pipe meets a box or branches off the profit pipe */
      var tc = pipe[1] - d0 > 0 || st.f1 > 0.01 ? LQ : EM, cc = (pipe[1] >= 1 && d0 < 1) || lv[1] > 0.97 ? LQ : EM;
      o += fil(VX - 6, T.y + T.h, -1, 1, tc) + fil(VX + 6, T.y + T.h, 1, 1, tc) + fil(VX - 6, c0.y, -1, -1, cc) + fil(VX + 6, c0.y, 1, -1, cc);
      C.forEach(function (c, j) { if (c.hid) return; o += fil(c.x + c.w, c.y + 12, 1, 1, (S ? S.ph[j + 1] - S.pt[j + 1] > 0.002 && S.pt[j + 1] < 0.02 : run ? pv[j] > 0 : pipe[j + 1] > 0 || lv[j] > 0.97) ? LQ : EM);
        if (j < 2) { var nc = pipe[j + 1] >= 1 ? LQ : EM, ex = c.x + c.w + 22; o += fil(ex - 6, C[j + 1].y, -1, -1, nc) + fil(ex + 6, C[j + 1].y, 1, -1, nc); } });
      o += VALVE;
      bands.forEach(function (g) { if (g.cx == null || g.n > 2) return; /* one valve per profit pipe, in a darker shade of its colour: each turns open when profit reaches its share; impact turns shut once donors are paid forward in full +25% (Nirvan, Dec 18) */
        var inl = Math.abs(g.cx - B0) < Math.abs(g.cx - B1) ? B0 : B1, sg = g.cx > inl ? 1 : -1, rn = Math.abs(g.cx - inl) - 7, vv = rn < 24, vx = vv ? g.cx : inl + sg * Math.min(16, rn / 2), vy = vv ? g.my - 16 : g.my;
        var op = S ? (S.act[g.n] >= 0 ? Math.min(1, Math.max(0, (S.t - S.act[g.n]) / 0.4)) : 0) : run ? (pipe[3] >= 1 ? 1 : 0) : (P > 0 ? 1 : 0); if (g.n === 2) op *= 1 - ivc; if (RM.matches) op = Math.round(op);
        var a = (vv ? 90 : 0) + 90 * (1 - op), vc = g.n === 2 ? '#6152a0' : g.n === 1 ? '#1f4f61' : '#3b5fa8';
        o += '<g transform="rotate(' + a.toFixed(1) + ' ' + vx.toFixed(1) + ' ' + vy.toFixed(1) + ')"><rect x="' + (vx - 8).toFixed(1) + '" y="' + (vy - 2.5).toFixed(1) + '" width="16" height="5" rx="2.5" fill="' + vc + '"/></g><circle cx="' + vx.toFixed(1) + '" cy="' + vy.toFixed(1) + '" r="3" fill="' + vc + '"/>'; });
      /* each share pours out of its pipe mouth as one unbroken spout: it arcs out over the lip, falls through the empty part of its
         section and glugs into the rising pool, like a hose pouring into a river (Nirvan) */
      if (S && !RM.matches) bands.forEach(function (g) { var k = S.PI[g.n], f = S.ph[k], a = S.pt[k], lf = g.lf || 0; if (!(f > 0.97 && a < 0.95 && lf < 1)) return; if (g.n === 2 && !iop) return;
        var my = g.top + g.h / 2, yb = g.top + g.h, sy = g.top + g.h * (1 - lf), t = now / 1000, c = BCOL[g.n], W0 = UP ? B0 : B1, dir = UP ? 1 : -1, X = function (dx) { return (W0 + dir * dx).toFixed(1); },
          gl = 0.5 + 0.5 * Math.sin(t * 9 + g.n * 2), sx = 13 + 1.2 * Math.sin(t * 4 + g.n), top = my - 5, bot = my + 5;
        o += '<g clip-path="url(#fmcb' + g.n + ')">'; /* stays inside its own section, so no boundary between sections ever moves */
        if (sy > my + 8) { var n = Math.max(3, Math.round((sy - my) / 3.5)), Lp = [], Rp = [];
          for (var i = 0; i <= n; i++) { var yy = my + 7 + (sy - my - 7) * i / n, fl = Math.max(0, (yy - (sy - 10)) / 10), w = 3.6 + 0.9 * gl * Math.sin(yy / 5 - t * 11) + 0.5 * Math.sin(yy / 7 - t * 7) + 7 * fl * fl, wb = 0.8 * Math.sin(yy / 9 - t * 5);
            Lp.unshift(X(sx + wb - w) + ',' + yy.toFixed(1)); Rp.push(X(sx + wb + w) + ',' + yy.toFixed(1)); }
          o += '<path d="M' + X(-2) + ',' + top + ' C' + X(sx * 0.7) + ',' + top + ' ' + X(sx + 4.2) + ',' + (my - 2) + ' ' + X(sx + 4.2) + ',' + (my + 7) + ' L' + Rp.join(' L') + ' L' + Lp.join(' L') + ' L' + X(sx - 4.2) + ',' + (my + 7) + ' C' + X(sx - 4.4) + ',' + (my + 5) + ' ' + X(sx * 0.4) + ',' + bot + ' ' + X(-2) + ',' + bot + ' Z" fill="' + c + '"/>';
          o += '<ellipse cx="' + X(sx) + '" cy="' + (sy + 1).toFixed(1) + '" rx="' + (10 + 2 * gl + 1.2 * Math.sin(t * 6)).toFixed(1) + '" ry="' + (2.6 + 1.2 * gl).toFixed(1) + '" fill="' + c + '"/>'; }
        else o += '<path d="M' + X(-2) + ',' + top + ' C' + X(10) + ',' + top + ' ' + X(14) + ',' + Math.min(sy, my) + ' ' + X(22 + 3 * gl) + ',' + (sy + 0.5).toFixed(1) + ' L' + X(-2) + ',' + Math.max(bot, sy + 2).toFixed(1) + ' Z" fill="' + c + '"/>'; /* surface at the mouth: the inflow just rolls out over it */
        o += '</g>'; });
      bands.forEach(function (g) { var my = g.n === 3 ? ay : g.top + g.h / 2, bc = g.wet ? BCOL[g.n] : EM; if (g.n === 2 && !iop) return;
        o += UP ? fil(B0, my - 5, -1, -1, bc) + fil(B0, my + 5, -1, 1, bc) : fil(B1, my - 5, 1, -1, bc) + fil(B1, my + 5, 1, 1, bc); }); /* every pipe joins its band from the side */
      /* words on top */
      if (!VID) { var tms = money(st.a0), tfs = Math.min(ph ? 46 : 54, (T.w - 28) / (0.5 * tms.length) / FK); /* the big lettering lives inside the tank, the slider sits beside it (Nirvan, Dec 17) */
        o += tx(T.x + T.w / 2, T.y + T.h / 2 + 6 * FK, tms, tfs, ' text-anchor="middle" style="font-family:Anton,Impact,sans-serif;font-variant-numeric:tabular-nums;letter-spacing:.01em" fill="#6152a0"') + tx(T.x + T.w / 2, T.y + T.h / 2 + 28 * FK, 'PROJECTED', 14, ' text-anchor="middle" style="font-family:Anton,Impact,sans-serif;letter-spacing:.06em" fill="#6152a0"') + tx(T.x + T.w / 2, T.y + T.h / 2 + 45 * FK, 'FILM EARNINGS', 14, ' text-anchor="middle" style="font-family:Anton,Impact,sans-serif;letter-spacing:.06em" fill="#6152a0"'); } else
      o += tx(T.x + T.w / 2 + (UP ? (VID ? 37 : 27) : 0), T.y + T.h / 2 - (VID ? 8 : 6), money(st.a0), VID ? 40 : 30, ' font-weight="700" text-anchor="' + (UP ? 'end' : 'middle') + '" style="font-variant-numeric:tabular-nums" fill="#1b1526"') + tx(T.x + T.w / 2, T.y + T.h / 2 + (VID ? 24 : 20) * FK, VID ? 'Funds generated by' : 'Projected', VID ? 21 : 16, ' text-anchor="middle" fill="#3a3245"') + tx(T.x + T.w / 2, T.y + T.h / 2 + (VID ? 50 : 40) * FK, VID ? 'WHAT A TRIP' : 'film earnings', VID ? 21 : 16, ' text-anchor="middle" fill="#3a3245"');
      /* each chamber shows its set budget; underneath, how much of it the earnings have paid so far */
      C.forEach(function (c, j) { if (c.hid) return; var mid = c.y + c.h / 2, u = NK * FK, pd = !j ? 'Funded by budget' : b[j] >= SIZES[j] - 1 ? 'Repaid!' : b[j] > 0 ? money(b[j]) + ' paid' : 'Not yet paid';
        o += tx(c.x + c.w / 2, mid - (VID ? 13 : 9) * u, money(j ? SIZES[j] : COSTS), (VID ? 22 : 14) * NK, ' font-weight="700" text-anchor="middle" fill="#1b1526"') + tx(c.x + c.w / 2, mid + (VID ? 11 : 7) * u, CNM[j], (VID ? 18 : CNM[j].length > 16 ? 12 : 13) * NK, ' text-anchor="middle" fill="#3a3245"') + tx(c.x + c.w / 2, mid + (VID ? 33 : 22) * u, pd, (VID ? 16 : 11) * NK, ' text-anchor="middle" font-weight="700" fill="' + (b[j] > 0 ? '#6152a0' : '#6b6478') + '"'); });
      /* a little burst of hearts and sparkles when the impact campaign starts filling, to pull the eye down to it (Nirvan) */
      if (S && S.sz >= 0 && !RM.matches && S.t - S.sz < 1.6) { var sT = S.t - S.sz; /* small sparkles as profit first reaches the split (Nirvan) */
        for (var si = 0; si < 8; si++) { var sa = si / 8 * Math.PI * 2 + 0.3, sd = si * 0.08, su = Math.max(0, sT - sd), spr = Math.min(1, su / 1.1), sop = su <= 0 ? 0 : spr < 0.2 ? spr / 0.2 : 1 - Math.pow((spr - 0.2) / 0.8, 2), srr = DR + 8 + 18 * (1 - Math.pow(1 - spr, 2)), ssc = (si % 2 ? 0.75 : 1.15) * (0.5 + 0.5 * Math.sin(spr * Math.PI));
          if (sop > 0) o += '<path transform="translate(' + (DCX + Math.cos(sa) * srr).toFixed(1) + ',' + (DCY + Math.sin(sa) * srr).toFixed(1) + ') scale(' + ssc.toFixed(2) + ')" d="M0,-7 L1.6,-1.6 L7,0 L1.6,1.6 L0,7 L-1.6,1.6 L-7,0 L-1.6,-1.6Z" fill="' + (si % 2 ? '#9a8fd0' : '#6152a0') + '" opacity="' + sop.toFixed(2) + '"/>'; } }
      if (BURST && !RM.matches) { var hT = (now - BURST) / 1000, gI = bands.filter(function (g) { return g.n === 2; })[0];
        if (gI && hT < 2.6) { var hx = B0 + BW / 2 + 20, hy = ctop + 34; /* bursts up from the final Profits total */
          for (var hi = 0; hi < 22; hi++) { var ang = -Math.PI * 0.5 + (hi / 21 - 0.5) * 2.6, d0 = (hi % 6) * 0.06, tt = Math.max(0, hT - d0), pr = Math.min(1, tt / 2), ez = 1 - Math.pow(1 - pr, 3), dist = (80 + (hi * 37) % 90) * ez, px = hx + Math.cos(ang) * dist * 1.25, py = hy + Math.sin(ang) * dist - 16 * ez, op = tt <= 0 ? 0 : pr < 0.12 ? pr / 0.12 : 1 - Math.pow((pr - 0.12) / 0.88, 2), sc = (hi % 3 === 1 ? 1.2 : 1.8) * (0.6 + 0.4 * ez);
            if (op <= 0) continue;
            o += hi % 3 === 2 ? '<path transform="translate(' + px.toFixed(1) + ',' + py.toFixed(1) + ') scale(' + sc.toFixed(2) + ')" d="M0,-7 L1.6,-1.6 L7,0 L1.6,1.6 L0,7 L-1.6,1.6 L-7,0 L-1.6,-1.6Z" fill="#9a8fd0" opacity="' + op.toFixed(2) + '"/>'
              : '<path transform="translate(' + px.toFixed(1) + ',' + py.toFixed(1) + ') scale(' + sc.toFixed(2) + ')" d="M0,6 C-9,0 -8,-7 -3.5,-7 C-1.5,-7 0,-5.5 0,-4 C0,-5.5 1.5,-7 3.5,-7 C8,-7 9,0 0,6Z" fill="' + (hi % 2 ? '#9a8fd0' : '#6152a0') + '" opacity="' + op.toFixed(2) + '"/>'; } } }
      svg.innerHTML = o;
      placeHot([[T.x, T.y, T.w, T.h]].concat(C.map(function (c) { return [c.x, c.y, c.w, c.h]; }), [[DCX - DR, DCY - DR, 2 * DR, 2 * DR]]), VBW, H);
    }
    function sealSt(e) { var s = fullSt(e); s.seal = 1; return s; }
    function fullSt(e) { var b = pour(e); return { e: e, f1: e / CAPE, a0: e, dial: e, flow: e, done: 1, pipe: [e > 0 ? 1 : 0, b[1] > 0 ? 1 : 0, b[2] > 0 ? 1 : 0, b[3] > 0 ? 1 : 0] }; }
    var shownE = E, dial = q('dial');
    function glide(to) { /* slider: move smoothly from what is showing to the new amount, without replaying */
      cancelAnimationFrame(raf); clearTimeout(refillT); valve(false); /* while adjusting, only the earnings tank fills; the drain stays sealed until Play */
      var from = shownE, T0 = performance.now(), D = matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : 450;
      (function step(now) {
        var u = D ? Math.min(1, (now - T0) / D) : 1, k = 1 - Math.pow(1 - u, 3), e = from + (to - from) * k;
        shownE = e; render(sealSt(u >= 1 ? to : e));
        if (u < 1) raf = requestAnimationFrame(step); else shownE = to;
      })(T0);
    }
    var refillT = 0;
    function refill() { /* after a play, the earnings tank quietly fills back up, ready to replay */
      valve(false);
      var T0 = performance.now();
      (function step(now) {
        var u = Math.min(1, (now - T0) / 700), k = 1 - Math.pow(1 - u, 3), st = fullSt(E);
        st.f1 = k * E / CAPE; st.dr = 1; render(st);
        if (u < 1) raf = requestAnimationFrame(step);
      })(T0);
    }
    function valve(o) { ks[0].classList.toggle('open', o); }
    function play() {
      cancelAnimationFrame(raf); clearTimeout(refillT); valve(true);
      if (matchMedia('(prefers-reduced-motion: reduce)').matches) { shownE = E; var z = fullSt(E); z.f1 = 0; z.dr = 1; render(z); btn.innerHTML = '&#8635; Replay'; PLAYED = E; VEND = performance.now(); return; }
      /* a small volume simulation: the earnings tank drains at a steady rate into the first chamber; a chamber that reaches its outlet
         spills into its pipe; liquid in a pipe always runs on down into the next chamber (it never vanishes); when the source stops,
         every chamber drains down to its outlet line and the pipes empty from the top, until everything has settled */
      var fin = split(pour(E)[3]), ftot = fin[0] + fin[1] + fin[2], FR = [0, 1, 2].map(function (n) { return ftot ? fin[n] / ftot : 0; });
      var Qp = Math.max(Math.max(E - SIZES[0], 0), 6e5) / 4.2, QT = Math.max(E / 1.6, Qp), PC = Qp * 0.4, XS = Qp * 0.5; /* the tank empties fast; the overflows then run on at a steady pace */
      var CAPS = [QT * 0.4, PC, PC, PC, PC * FR[2], PC * FR[0], PC * FR[1]], SD = 1.5, RATE = [QT, QT, Qp * 1.8, Qp, Qp * SD * Math.max(FR[2], SPLIT[2]), Qp * SD * FR[0], Qp * SD * FR[1]], OM = [1, 1.8, 1]; /* Nirvan: Deferred pay fills faster (producer investment spills 1.8x harder into it); the split pours out into the profit sections more slowly */
      var PV = pour(E), VOL = [E, E - PV[0], E - PV[0] - PV[1], PV[3], fin[2], fin[0], fin[1]];
      CAPS = CAPS.map(function (c, k) { return Math.min(c, VOL[k] * 0.6); }); CAPS[0] = 0; /* no Marketing chamber: the tank's pipe is pipe 1, straight into Producer investment */ /* a pipe never needs more than the liquid that will pass through it, so small profits still get through (Nirvan: $2.25M stalled) */
      var CAP = SIZES.slice(), tank = E, L = [0, 0, 0], ex = [0, 0, 0], pv = [0, 0, 0, 0, 0, 0, 0], del = [0, 0, 0, 0, 0, 0, 0], D = [0, 0, 0], BA = [0, 0, 0];
      var Pc = 0, capHit = false, FRT = [0, 0, 0], ORDER = [2, 1, 0], /* impact, then filmmaker equity, then the creative team (Nirvan) */ PI = { 2: 4, 0: 5, 1: 6 }, BEAT = 0.22, THR = (function () { var t = {}, a = 0, up = VID || innerWidth > 600; (up ? [2, 1, 0] : [0, 1, 2]).forEach(function (n) { var e = a + SPLIT[n]; t[n] = Math.min(2 * e, 2 * (1 - a), 1); a = e; }); return t; })(), act = [-1, -1, -1], off = [-1, -1, -1], dstart = -1, lastIn = [-9, -9, -9], first = [-1, -1, -1], simT = 0;
      var tHz = -1, tEmp = -1, VO = 450, T0 = performance.now(), last = T0, EPS = Math.max(E, 1) * 1e-4;
      function pipeIn(k, q, dt) { /* liquid enters pipe k; once the pipe has filled it delivers out the bottom; when the inflow stops it empties from the top */
        if (!CAPS[k]) return q * dt;
        pv[k] += q * dt; var out = 0;
        if (pv[k] >= CAPS[k] - 1e-9 || (q <= 0 && pv[k] > 0)) del[k] = 1; /* once the inflow stops, whatever is in the pipe runs on out */
        if (del[k]) { out = Math.min(pv[k], (q > 0 ? q : RATE[k]) * dt); pv[k] -= out; if (q <= 0 && pv[k] < EPS * 0.2) { out += pv[k]; pv[k] = 0; del[k] = 0; } } /* a full pipe passes on exactly what comes in, so it never empties and refills mid-pour (Nirvan saw the producer pipe replay) */
        return out; }
      function intoChamber(j, v) { if (v <= 0) return; if (first[j] < 0) first[j] = simT; lastIn[j] = simT; var room = CAP[j] - L[j], a = Math.min(room, v); L[j] += a; ex[j] += v - a; }
      function stepSim(dt) {
        simT += dt;
        var q0 = Math.min(tank, QT * dt) / dt; tank -= q0 * dt; if (tank < EPS) { tank = 0; }
        intoChamber(0, pipeIn(0, q0, dt));
        for (var j = 0; j < 3; j++) { var o = CAP[j] ? Math.min(ex[j], Qp * OM[j] * 1.25 * Math.max(0.3, Math.min(1, Math.sqrt(ex[j] / XS))) * dt) : ex[j]; /* no chamber under the tank: its drain pipe carries the flow straight on at the tank's pace, so nothing lingers in it (Nirvan) */ /* outflow grows with the head above the outlet, so a chamber passing liquid on rises above the dashed line (Nirvan) */ if (ex[j] - o < EPS * 0.2) o = ex[j]; ex[j] -= o; FRT[j] += (Math.min(1, o / dt / Qp) - FRT[j]) * Math.min(1, dt * 5); /* how hard it is spilling, eased */ var got = pipeIn(j + 1, o / dt, dt);
          if (j < 2) intoChamber(j + 1, got); else if (got > 0) { if (dstart < 0) dstart = simT; var s0 = split(Pc); Pc += got; var s1 = split(Pc); capHit = s1[2] >= IMPACT_CAP - 1; for (var n = 0; n < 3; n++) D[n] += s1[n] - s0[n]; } /* profit divides as it arrives, so the impact share stops at its cap */ }
        /* the donut lights up slice by slice on a beat, and each slice then pours into its own pipe in the same order */
        ORDER.forEach(function (n, i) { if (dstart < 0 || simT < dstart + THR[n] * RING_T || !FR[n]) return; if (act[n] < 0) act[n] = simT;
          var r = Math.min(D[n], RATE[PI[n]] * dt); if (D[n] - r < EPS * 0.1) r = D[n]; D[n] -= r; BA[n] += pipeIn(PI[n], r / dt, dt);
          if (off[n] < 0 && n === 2 && capHit && D[2] < EPS && pv[PI[2]] < EPS * 0.2) off[n] = simT; /* impact is repaid in full: its slice goes quiet while the others keep flowing */
          if (off[n] < 0 && (!i || (off[ORDER[i - 1]] >= 0 && simT >= off[ORDER[i - 1]] + BEAT)) && !tank && pv[3] + ex[2] + ex[1] + ex[0] + pv[1] + pv[2] < EPS && D[n] < EPS && pv[PI[n]] < EPS * 0.2) off[n] = simT; });
      }
      function settled() { var lt = Math.max(lastIn[0], lastIn[1], lastIn[2]); return !tank && pv.every(function (v) { return v < EPS; }) && ex.every(function (v) { return v < EPS; }) && D.every(function (v) { return v < EPS; }) && simT - lt > 1.4 && ORDER.every(function (n) { return !FR[n] || (off[n] >= 0 && simT - off[n] > 0.45); }); }
      function snap() { var sim = { sz: dstart, fr: FRT.slice(), b: [L[0], L[1], L[2], BA[0] + BA[1] + BA[2]], bp: [BA[0], BA[1], BA[2], 0], L: L.slice(), ex: ex.slice(), xs: XS, ph: [], pt: [], t: simT, lastIn: lastIn.slice(), first: first.slice(), act: act.slice(), off: off.slice(), PI: PI };
        pv.forEach(function (v, k) { var f = CAPS[k] ? Math.min(1, v / CAPS[k]) : 0; if (del[k]) { sim.ph.push(1); sim.pt.push(1 - f); } else { sim.ph.push(f); sim.pt.push(0); } });
        return sim; }
      (function step(now) {
        var t = now - T0, st = { e: E, a0: E, pipe: [0, 0, 0, 0], vo: tEmp < 0 ? Math.min(1, t / VO) : Math.max(0, 1 - Math.max(0, simT - tEmp - 0.15) / 0.5) }; /* the valve closes quietly soon after the tank is empty, not at the end (Nirvan) */
        if (t > VO) { var dt = Math.min(0.05, (now - last) / 1000); for (var n = 0; n < 4; n++) stepSim(dt / 4); }
        last = now;
        if (tEmp < 0 && !tank && ex[0] < EPS && pv[1] < EPS * 0.2 && !del[1]) tEmp = simT; /* the valve shuts only once the drain pipe below it is empty (Nirvan) */ if (tHz < 0 && BA[2] > 0) tHz = simT; var sim = snap(), paid = L[0] + L[1] + L[2] + BA[0] + BA[1] + BA[2]; st.sim = sim; st.f1 = tank / CAPE; st.flow = paid; st.dial = paid; st.pipe = sim.ph.slice(0, 4);
        var end = t > VO && settled();
        if (end) { st = fullSt(E); st.f1 = 0; st.dr = 1; st.vo = 0; }
        st.done = end; if (end && E > BE && !RM.matches) BURST = performance.now(); render(st); shownE = E;
        if (end && BURST) { var fs = st; (function cel(n2) { if (n2 - BURST < 2600) { render(fs); raf = requestAnimationFrame(cel); } else { BURST = 0; render(fs); } })(performance.now()); } /* the big burst of hearts waits for the final amount (Nirvan) */
        if (end) { btn.innerHTML = '&#8635; Replay'; PLAYED = E; VEND = performance.now(); } /* the earnings tank stays drained: everything it held now sits in the chambers below (Nirvan) */
        else raf = requestAnimationFrame(step);
      })(T0);
    }
    var pop = q('pop'), popT = 0;
    function cheer(v) {
      var t = v >= CAPE ? 'Huge success! Wow!!!'
        : v >= 9000000 ? 'Whoa, dreaming big! Let’s hope you’re right.'
        : v >= 6000000 ? 'Now we’re talking!'
        : v > BE ? 'Profit! Additional impact begins.'
        : v >= BE - 1 ? 'We broke even! A small miracle.'
        : v >= 1000000 ? 'Paying back 13+ years of work.'
        : v >= INVEST ? 'We paid back the producers’ cash investment!'
        : 'We didn’t make a profit. Most films don’t. But at least we finished the movie!';
      if (t === lastCheer && pop.classList.contains('on')) { clearTimeout(popT); popT = setTimeout(function () { pop.classList.remove('on'); }, 3200); return; }
      lastCheer = t; pop.textContent = t; pop.classList.add('on'); clearTimeout(popT); popT = setTimeout(function () { pop.classList.remove('on'); }, 3200);
    }
    var lastCheer = '';
    function setE(v, fromSlider) { if (Math.abs(v - BE) < 25000) v = BE; var old = E; E = Math.min(CAPE, Math.max(STEPS[0], v)); if (!fromSlider) sl.value = nearest(E); if (E !== PLAYED && /Replay/.test(btn.textContent)) btn.innerHTML = '&#9654; Play'; /* a new amount is a new model: Play, not Replay (Nirvan, Dec 18) */ if (E === old && shownE === E) return; glide(E); cheer(E); }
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
    /* film budget variables: every one is editable and recomputes the whole model at once */
    var VARS = {
      costs: { get: function () { return COSTS; }, set: function (n) { var dm = n - COSTS; GOAL += dm; if (LINK) DONATED = Math.max(6e5, DONATED + dm); COSTS = n; } /* a bigger marketing line raises the budget; linked, philanthropy covers it, so break-even stays put and the donor share grows (Nirvan) */, min: 2e5, max: 3e6, step: 1e4 }, /* marketing: default $350K, can drop to $50K (Nirvan) */
      invest: { get: function () { return INVEST; }, set: function (n) { if (LINK) { var base = Math.min(DONATED, GOAL), nd = Math.min(GOAL, Math.max(6e5, base - (n - INVEST))); n = INVEST + (base - nd); DONATED = DONATED > GOAL && nd === GOAL ? DONATED : nd; } INVEST = n; }, /* linked: more producer investment means less needed from donors, so the budget stays $3.4M (Nirvan) */ min: 45e4, max: 3e6, step: 1e4 },
      defer: { get: function () { return DEFER; }, set: function (n) { DEFER = n; }, min: 135e4, max: 25e5, step: 1e4 }, /* sweat equity capped at $2.5M (Nirvan) */
      donated: { get: function () { return DONATED; }, set: function (n) { if (LINK) INVEST = Math.max(45e4, INVEST + Math.max(0, GOAL - n) - Math.max(0, GOAL - DONATED)); DONATED = n; }, /* the budget stays $3.4M: raise less from donors and producer investment covers the gap (Nirvan) */ min: 6e5, max: 1e7, step: 1e3, full: 1 },
      ret: { get: function () { return RET; }, set: function (n) { RET = n; }, pct: 1, max: 1 }
    };
    function fmtVar(k, v) { var d = VARS[k]; return d.pct ? Math.round(v * 1000) / 10 + '%' : d.full ? moneyFull(v) : money(v); }
    function parseVar(k, raw) {
      var d = VARS[k], t = String(raw).toLowerCase().replace(/[$,%\s]/g, ''), m = t.match(/^(\d*\.?\d+)(m|mil|million|k|thousand)?$/); if (!m) return NaN;
      var n = parseFloat(m[1]), u = m[2] || '';
      if (d.pct) return Math.min(d.max, Math.max(0, n / 100));
      n = u[0] === 'm' ? n * 1e6 : (u === 'k' || u === 'thousand') ? n * 1e3 : n < 10 ? n * 1e6 : n < 1000 ? n * 1e3 : n; /* "750" means $750K, "1.35" means $1.35M */
      return Math.min(d.max, Math.max(d.min || 0, Math.round(n / d.step) * d.step));
    }
    var vins = [].slice.call(root.querySelectorAll('input[data-var]'));
    function syncVars() { vins.forEach(function (i) { var k = i.dataset.var, v = VARS[k].get(); if (i.type === 'range') { if (document.activeElement !== i) i.value = v; var o = root.querySelector('[data-vv=' + k + ']'); if (o) o.textContent = fmtVar(k, v); } else if (document.activeElement !== i) i.value = fmtVar(k, v); });
      q('vinv').textContent = money(INVEST); q('vdef').textContent = money(DEFER); }
    function setVar(k, n) { if (isNaN(n) || n === VARS[k].get()) return; VARS[k].set(n); model(); E = Math.min(E, CAPE); sl.value = nearest(E); cancelAnimationFrame(raf); clearTimeout(refillT); valve(false); shownE = E; render(sealSt(E)); }
    var VDEF = {}; Object.keys(VARS).forEach(function (k) { VDEF[k] = VARS[k].get(); }); /* the starting figures, for Reset */
    var lkb = root.querySelector('.fmlink'), lkt = root.querySelector('[data-lk]');
    function setLink(on) { LINK = on; if (!lkb) return; lkb.setAttribute('aria-pressed', on ? 'true' : 'false'); lkb.querySelector('span').textContent = on ? 'Linked' : 'Unlinked'; if (lkt) lkt.textContent = on ? 'Budget stays at $3.4M. Philanthropy and producer investment balance each other.' : 'Each figure moves on its own, so the total budget changes.'; } /* Nirvan: link/unlink a fixed $3.4M budget */
    if (lkb) lkb.addEventListener('click', function () { setLink(!LINK); });
    var fmm = root.querySelector('.fmmore'), fmd = root.querySelector('.fmdet'); if (fmm && fmd) fmm.addEventListener('click', function () { var op = fmd.hidden; fmd.hidden = !op; fmm.setAttribute('aria-expanded', op ? 'true' : 'false'); fmm.firstChild.nodeValue = op ? 'Hide details ' : 'See details '; fmm.classList.toggle('on', op); }); /* the report opens short: the key numbers and summary; details on request (Nirvan) */
    var brs = root.querySelector('.fmbreset'); if (brs) brs.addEventListener('click', function () { setLink(true); ['costs', 'donated'].concat(Object.keys(VDEF).filter(function (k) { return k !== 'donated' && k !== 'costs'; })).forEach(function (k) { setVar(k, VDEF[k]); }); syncVars(); budget(); }); /* back to the planned marketing, producer investment, deferred pay and philanthropy */
    var rst = root.querySelector('.fmreset'); if (rst) rst.addEventListener('click', function () { setLink(true); ['costs', 'donated'].concat(Object.keys(VDEF).filter(function (k) { return k !== 'donated' && k !== 'costs'; })).forEach(function (k) { setVar(k, VDEF[k]); }); syncVars(); setE(EDEF); });
    vins.forEach(function (inp) {
      var k = inp.dataset.var;
      if (inp.type === 'range') { inp.addEventListener('input', function () { setVar(k, +inp.value); syncVars(); }); return; }
      var go = function () { setVar(k, parseVar(k, inp.value)); inp.value = fmtVar(k, VARS[k].get()); syncVars(); };
      inp.addEventListener('change', go);
      inp.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); go(); inp.select(); } else if (e.key === 'Escape') { inp.value = fmtVar(k, VARS[k].get()); inp.blur(); } });
      inp.addEventListener('focus', function () { inp.select(); });
    });
    var vh = root.querySelector('.fmvh'), vb = root.querySelector('.fmvb');
    if (vh && vb) vh.addEventListener('click', function () { var o = vh.getAttribute('aria-expanded') !== 'true'; vh.setAttribute('aria-expanded', o); vb.hidden = !o; });
    syncVars();
    (function () { var lv = root.querySelector('.fmlive'); if (lv && !lv.closest('.fmctr') && lv.parentNode !== fm) fm.appendChild(lv); var pp = root.querySelector('.fmpop'), cr = root.querySelector('.fmtrack'); if (pp && cr && pp.parentNode !== cr) cr.appendChild(pp); })(); /* the cheer bubble travels with the slider */ /* Play sits under the earnings slider (Nirvan, Dec 17) */
    btn.addEventListener('click', play);
    /* Make my video (Nirvan, Dec 17): records the visitor's own level as a phone-shaped clip (the cascade, then a short
       Follow the money montage) they can download, with the same share links as the Join us thank-you screen */
    (function () {
      var VW = 720, VH = 1280, K = VW / 540, HD = 104, DESERT = '/_blob/1f4aaa7f198aa9c7a5f19ccc6c2b22cd';
      var vb = document.createElement('button'); vb.type = 'button'; vb.className = 'fmvid'; vb.innerHTML = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12"/><path d="M7 8l5-5 5 5"/><path d="M5 13v6a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-6"/></svg>Share'; vb.setAttribute('aria-label', 'Share this as a video');
      vb.classList.add('fmcorner'); (card || fm).appendChild(vb); /* Share sits in the lower-left corner of the sample model (Nirvan, Dec 18) */
      (function () { var sl2 = root.querySelector('.fmsl'), tv = root.querySelector('.fmthv'), ee = root.querySelector('[data-rp=ee]'); if (!sl2 || !tv || !ee) return;
        function up() { var mn = +sl2.min || 0, mx = +sl2.max || 1, f = mx > mn ? (sl2.value - mn) / (mx - mn) : 0, w = sl2.offsetWidth; tv.textContent = ee.textContent; var hw = tv.offsetWidth / 2, x = 9 + (w - 18) * f; tv.style.left = Math.max(hw, Math.min(w - hw, x)).toFixed(1) + 'px'; sl2.style.setProperty('--fp', x.toFixed(1) + 'px'); var pp = root.querySelector('.fmtrack .fmpop'); if (pp) { var pw = pp.offsetWidth, pl = Math.max(0, Math.min(w - pw, x - pw / 2)); pp.style.left = pl.toFixed(1) + 'px'; pp.style.setProperty('--ax', (x - pl).toFixed(1) + 'px'); } }
        function up3() { var tr = sl2.parentNode, be = root.querySelector('.fmctr .fmbe'), bv = root.querySelector('[data-fm=be]'); if (!be || !bv || !tr) return; var w = sl2.offsetWidth, tl = tr.getBoundingClientRect().left, br = be.getBoundingClientRect(), bx = br.left + br.width / 2 - tl;
          var bt = tr.querySelector('.fmbet'); if (!bt) { bt = document.createElement('span'); bt.className = 'fmbet'; bt.setAttribute('aria-hidden', 'true'); tr.appendChild(bt); } bt.textContent = bv.textContent; bt.style.left = bx.toFixed(1) + 'px';
          var a = tv.getBoundingClientRect(), b = bt.getBoundingClientRect(); bt.style.visibility = a.right > b.left - 6 && a.left < b.right + 6 ? 'hidden' : '';
          var pf = tr.querySelector('.fmprof'); if (!pf) { pf = document.createElement('span'); pf.className = 'fmprof'; pf.textContent = 'Profitable'; tr.appendChild(pf); } pf.style.left = ((bx + w - 9) / 2).toFixed(1) + 'px'; pf.style.visibility = '';
          var pr = pf.getBoundingClientRect(), hit = function (e) { if (!e) return false; var r = e.getBoundingClientRect(); return r.right > pr.left - 8 && r.left < pr.right + 8 && r.bottom > pr.top && r.top < pr.bottom; }; if (hit(root.querySelector('.fmctr .fmbx span')) || hit(tr.querySelector('.fmticks span:last-child'))) pf.style.visibility = 'hidden'; }
        function up4() { var bxe = root.querySelector('.fmctr .fmbx'), t0 = tr0.querySelector('.fmticks span:first-child'); if (bxe && t0) { bxe.style.transform = ''; var a = t0.getBoundingClientRect(), b = bxe.getBoundingClientRect(); if (b.left < a.right + 10) bxe.style.transform = 'translateX(calc(-50% + ' + (a.right + 10 - b.left).toFixed(1) + 'px))'; } /* "break-even point" steps right of "$100K" when they would touch */
          var pp = root.querySelector('.fmtrack .fmpop'); if (!pp) return; var w = sl2.offsetWidth; if (w === lastW) return; lastW = w; var m = pp.cloneNode(false); m.removeAttribute('data-fm'); m.removeAttribute('aria-live'); m.style.cssText = 'visibility:hidden;left:0;top:0'; tr0.appendChild(m); var hs = CHEERS.map(function (t) { m.textContent = t; return m.offsetHeight; }); tr0.removeChild(m); var bz = root.querySelector('.fmctr .fmbez') || tr0; bz.style.marginBottom = (Math.max.apply(null, hs) - Math.min.apply(null, hs) + (innerWidth <= 600 ? 0 : 12)) + 'px'; } /* room under the slider for the tallest comment, fixed per screen width so nothing below jumps */
        var tr0 = sl2.parentNode, lastW = -1, CHEERS = ['Huge success! Wow!!!', 'Whoa, dreaming big! Let’s hope you’re right.', 'Now we’re talking!', 'Profit! Additional impact begins.', 'We broke even! A small miracle.', 'Paying back 13+ years of work.', 'We paid back the producers’ cash investment!', 'We didn’t make a profit. Most films don’t. But at least we finished the movie!'];
        var up0 = up; up = function () { up0(); up3(); up4(); }; /* $X above the break-even tick, "Profitable" under the stretch past it (Nirvan, Dec 17) */
        function tch(e) { var t = e.touches && e.touches[0]; if (!t) return; var r = sl2.getBoundingClientRect(), mn = +sl2.min || 0, mx = +sl2.max || 1, f = Math.max(0, Math.min(1, (t.clientX - r.left - 9) / (r.width - 18))), v = Math.round(mn + f * (mx - mn)); if (+sl2.value !== v) { sl2.value = v; sl2.dispatchEvent(new Event('input', { bubbles: true })); } }
        sl2.addEventListener('touchstart', tch, { passive: true }); sl2.addEventListener('touchmove', tch, { passive: true }); /* phones: the first touch anywhere on the bar moves the dot there, and dragging follows the finger (Nirvan, Dec 19) */
        sl2.addEventListener('input', up); var ppo = root.querySelector('.fmpop'); if (ppo) new MutationObserver(up).observe(ppo, { childList: true, characterData: true, subtree: true }); new MutationObserver(up).observe(ee, { childList: true, characterData: true, subtree: true }); addEventListener('resize', up); up(); setTimeout(up, 300); })(); /* the amount rides above the slider's dot (Nirvan, Dec 17) */
      var cs = document.createElement('style'); cs.textContent = '#wat-imp .fmvid{display:inline-flex;align-items:center;gap:6px;min-height:44px;padding:0 8px;border:0;border-radius:8px;background:none;color:#6152a0;font:700 16px/1 inherit;font-family:inherit;cursor:pointer}#wat-imp .fmvid:hover{text-decoration:underline}#wat-imp div.fmcard{position:relative;padding-bottom:64px!important}#wat-imp .fmvid.fmcorner{position:absolute;left:12px;bottom:10px;z-index:3}#wat-imp .fmvid:focus-visible{outline:2px solid #1b1526;outline-offset:3px}'
        + '.wat-vm{position:fixed;inset:0;z-index:2147483000;background:rgba(18,14,26,.78);display:flex;align-items:center;justify-content:center;padding:16px;font-family:"Source Sans 3",sans-serif}.wat-vm[hidden]{display:none}'
        + '.wat-vm .vc{position:relative;background:#fff;border-radius:16px;padding:18px 18px 20px;max-width:440px;width:100%;max-height:calc(100vh - 32px);overflow:auto;text-align:center;color:#1b1526}'
        + '.wat-vm .vx{position:absolute;top:8px;right:10px;width:40px;height:40px;border:0;background:none;font-size:28px;line-height:1;color:#3a3245;cursor:pointer}'
        + '.wat-vm .vt{margin:4px 40px 12px;font-weight:700;font-size:18px;color:#6152a0}.wat-vm canvas,.wat-vm video{display:block;margin:0 auto;width:auto;height:min(56vh,520px);aspect-ratio:9/16;border-radius:10px;background:#f6f3fc}'
        + '.wat-vm .va{margin-top:14px;display:grid;gap:10px}.wat-vm .vdl{display:inline-flex;align-items:center;justify-content:center;min-height:46px;border-radius:999px;background:#6152a0;color:#fff;font-weight:700;font-size:16px;text-decoration:none}'
        + '.wat-vm .vsb{min-height:44px;border-radius:999px;border:2px solid #6152a0;background:#fff;color:#6152a0;font:700 16px/1 inherit;font-family:inherit;cursor:pointer}'
        + '.wat-vm .vo,.wat-vm .vf{display:flex;flex-wrap:wrap;justify-content:center;gap:8px}.wat-vm .vf button{min-height:44px;padding:0 16px;border-radius:999px;border:2px solid #6152a0;background:#fff;color:#6152a0;font:700 15px/1 inherit;font-family:inherit;cursor:pointer}.wat-vm .vf button:hover{background:#f6f3fc}.wat-vm .vlk{min-height:44px;border:0;background:none;color:#5b6478;font:600 14px/1 inherit;font-family:inherit;text-decoration:underline;cursor:pointer}.wat-vm .vo[hidden]{display:none}.wat-vm .vo a,.wat-vm .vo button{padding:9px 14px;border-radius:999px;background:#f6f3fc;color:#3a3245;font:600 15px/1 inherit;font-family:inherit;text-decoration:none;border:0;cursor:pointer}'
        + '.wat-vm .vsh{min-height:48px;border:0;border-radius:999px;background:#6152a0;color:#fff;font:700 17px/1 inherit;font-family:inherit;cursor:pointer}.wat-vm .vsh:hover{background:#544594}.wat-vm .vdl2{color:#6152a0;font-weight:700;font-size:15px}.wat-vm .vn{margin:10px 0 0;text-align:center;font-size:14px;color:#5b6478}.wat-vm [hidden]{display:none!important}';
      document.head.appendChild(cs);
      var m = document.createElement('div'); m.className = 'wat-vm'; m.hidden = true; m.setAttribute('role', 'dialog'); m.setAttribute('aria-modal', 'true'); m.setAttribute('aria-label', 'Your video');
      m.innerHTML = '<div class="vc"><button type="button" class="vx" aria-label="Close">&times;</button><p class="vt">Generating your video&hellip;</p><canvas width="' + VW + '" height="' + VH + '"></canvas><video playsinline controls hidden></video><p class="vn" hidden></p>'
        + '<div class="va" hidden><button type="button" class="vsh">Share video</button><div class="vf"><button type="button">WhatsApp</button><button type="button">Text</button><button type="button">Email</button></div><button type="button" class="vlk" aria-expanded="false">or share a link instead</button><div class="vo" hidden><a data-net="email">Email</a><a data-net="sms">Text</a><a data-net="whatsapp" target="_blank" rel="noopener">WhatsApp</a><a data-net="facebook" target="_blank" rel="noopener">Facebook</a><a data-net="x" target="_blank" rel="noopener">X</a><a data-net="linkedin" target="_blank" rel="noopener">LinkedIn</a><button type="button" class="vcp">Copy link</button></div><a class="vdl2" download>Download video</a></div></div>';
      document.body.appendChild(m);
      var cv = m.querySelector('canvas'), cx = cv.getContext('2d'), vid = m.querySelector('video'), va = m.querySelector('.va'), vt = m.querySelector('.vt'), vn = m.querySelector('.vn'), dl = m.querySelector('.vdl2'), vo = m.querySelector('.vo'), vsh = m.querySelector('.vsh'), vcp = m.querySelector('.vcp'), file = null, ptxt = '';
      var rec = null, loop = 0, url = '', busy = false, fontCss = null, desert = null, cur = null, pend = false, link = '';
      vsh.addEventListener('click', function () { if (file && navigator.share) navigator.share({ files: [file], title: 'WHAT A TRIP: Follow the money', text: ptxt + ' ' + link }).catch(function () {}); else dl.click(); }); /* the phone's own share menu: Messages, WhatsApp, Instagram and the rest (Nirvan) */
      m.querySelectorAll('.vf button').forEach(function (b) { b.addEventListener('click', function () { vsh.click(); }); }); /* these send the video file itself, through the share menu (Nirvan: video first) */
      var vlk = m.querySelector('.vlk'), vol = m.querySelector('.vo'); vlk.addEventListener('click', function () { var o = vol.hidden; vol.hidden = !o; vlk.setAttribute('aria-expanded', String(o)); });
      vcp.addEventListener('click', function () { if (navigator.clipboard) navigator.clipboard.writeText(link).then(function () { vcp.textContent = 'Link copied!'; setTimeout(function () { vcp.textContent = 'Copy link'; }, 2200); }); });
      function shut() { m.hidden = true; if (rec && rec.state !== 'inactive') { rec.onstop = null; rec.stop(); } rec = null; cancelAnimationFrame(loop); if (VID) { VID = 0; var z = fullSt(E); z.f1 = 0; z.dr = 1; render(z); } vb.focus(); }
      m.querySelector('.vx').addEventListener('click', shut); m.addEventListener('click', function (e) { if (e.target === m) shut(); });
      document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !m.hidden) shut(); });
      /* the drawing inside the video uses the page's own font, packed into the picture */
      function getFonts() { if (fontCss) return fontCss; fontCss = fetch('https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;700&display=swap').then(function (r) { return r.text(); }).then(function (t) {
          var fs = t.split('@font-face').filter(function (b) { return /U\+0000-00FF/.test(b); });
          return Promise.all(fs.map(function (b) { var u = (b.match(/url\(([^)]+)\)/) || [])[1], w = (b.match(/font-weight:\s*(\d+)/) || [])[1] || '400'; if (!u) return '';
            return fetch(u).then(function (r) { return r.blob(); }).then(function (bl) { return new Promise(function (ok) { var fr = new FileReader(); fr.onload = function () { ok("@font-face{font-family:'Source Sans 3';font-weight:" + w + ";src:url(" + fr.result + ") format('woff2')}"); }; fr.readAsDataURL(bl); }); }); }));
        }).then(function (a) { return a.join(''); }).catch(function () { return ''; }); return fontCss; }
      function getDesert() { if (desert) return desert; desert = new Promise(function (ok) { var i = new Image(); i.crossOrigin = 'anonymous'; i.onload = function () { ok(i); }; i.onerror = function () { ok(null); }; i.src = DESERT; }); return desert; }
      var FC = '';
      function grabSvg() { if (pend) return; pend = true; var s = new XMLSerializer().serializeToString(svg), r = svg.getAttribute('viewBox').split(' ');
        s = s.replace(/^<svg([^>]*)>/, function (a, at) { at = at.replace(/\s(width|height|style|class)="[^"]*"/g, ''); return '<svg' + at + ' width="' + r[2] + '" height="' + r[3] + '"><style>' + FC + "text{font-family:'Source Sans 3',sans-serif}</style>"; });
        var i = new Image(), u = URL.createObjectURL(new Blob([s], { type: 'image/svg+xml' })); i.onload = function () { cur = { img: i, w: +r[2], h: +r[3] }; URL.revokeObjectURL(u); pend = false; }; i.onerror = function () { URL.revokeObjectURL(u); pend = false; }; i.src = u; }
      function wrap(t, x, y, w, lh) { var ws = t.split(' '), ln = '', n = 0; ws.forEach(function (wd) { var tr = ln ? ln + ' ' + wd : wd; if (cx.measureText(tr).width > w && ln) { cx.fillText(ln, x, y + n * lh); n++; ln = wd; } else ln = tr; }); if (ln) { cx.fillText(ln, x, y + n * lh); n++; } return n; }
      function rr(x, y, w, h, r) { cx.beginPath(); cx.moveTo(x + r, y); cx.arcTo(x + w, y, x + w, y + h, r); cx.arcTo(x + w, y + h, x, y + h, r); cx.arcTo(x, y + h, x, y, r); cx.arcTo(x, y, x + w, y, r); cx.closePath(); }
      function header(img) {
        cx.fillStyle = '#f6f3fc'; cx.fillRect(0, 0, 540, 960);
        if (img) { var ar = img.width / img.height, w = Math.max(540, HD * ar), h = w / ar; cx.save(); cx.beginPath(); cx.rect(0, 0, 540, HD); cx.clip(); cx.drawImage(img, (540 - w) / 2, (HD - h) * 0.4, w, h); cx.restore(); } else { cx.fillStyle = '#4a3f78'; cx.fillRect(0, 0, 540, HD); }
        var g = cx.createLinearGradient(0, 0, 0, HD); g.addColorStop(0, 'rgba(27,21,38,.15)'); g.addColorStop(1, 'rgba(27,21,38,.55)'); cx.fillStyle = g; cx.fillRect(0, 0, 540, HD);
        cx.textAlign = 'center'; cx.fillStyle = '#fff'; cx.font = "600 11px 'Source Sans 3',sans-serif"; if ('letterSpacing' in cx) cx.letterSpacing = '2px'; cx.fillText('A FILM MODEL BY', 270, 26);
        if ('letterSpacing' in cx) cx.letterSpacing = '1.5px'; cx.font = "40px Anton,sans-serif"; cx.fillText('WHAT A TRIP', 270, 68); if ('letterSpacing' in cx) cx.letterSpacing = '1px'; cx.font = "600 15px 'Source Sans 3',sans-serif"; cx.fillText('The Rick Doblin Story', 270, 89); if ('letterSpacing' in cx) cx.letterSpacing = '0px'; }
      function title(t, y, sz) { cx.textAlign = 'center'; cx.fillStyle = '#6152a0'; cx.font = (sz || 50) + "px Anton,sans-serif"; cx.fillText(t, 270, y); }
      function cascade(img, cap, ca) {
        var c = cur, sw = 528, top = HD + 14;
        if (c) { var h = c.h * sw / c.w; cx.drawImage(c.img, 6, top, sw, h); }
        cx.textAlign = 'right'; cx.fillStyle = '#6152a0'; cx.font = "24px Anton,sans-serif"; cx.fillText('IF THE FILM EARNS', 528, top + 40); cx.font = "76px Anton,sans-serif"; cx.fillText(money(E).toUpperCase(), 528, top + 116);
        if (cap && ca > 0) { cx.globalAlpha = ca; cx.textAlign = 'center'; cx.fillStyle = '#3a3245'; cx.font = "600 21px 'Source Sans 3',sans-serif"; var y = c ? top + c.h * sw / c.w + 40 : 700; wrap(cap, 270, Math.min(y, 960 - 60 - 29 * 5), 490, 29); cx.globalAlpha = 1; }
        cx.textAlign = 'center'; cx.fillStyle = '#6152a0'; cx.font = "700 18px 'Source Sans 3',sans-serif"; cx.fillText('whatatrip.com/impact', 270, 936); }
      function slideBudget() { var tot = 0; BDG.forEach(function (g) { g.v = g.it.reduce(function (a, i) { return a + i[1]; }, 0); tot += g.v; });
        title('FOLLOW THE MONEY', HD + 64); cx.fillStyle = '#3a3245'; cx.font = "700 20px 'Source Sans 3',sans-serif"; cx.fillText('Where our ' + bdMoney(tot) + ' budget goes', 270, HD + 96);
        var cX = 270, cY = HD + 250, R = 120, a = -Math.PI / 2; BDG.forEach(function (g) { var b = a + 2 * Math.PI * g.v / tot; cx.beginPath(); cx.arc(cX, cY, R, a, b); cx.arc(cX, cY, R * 0.56, b, a, true); cx.closePath(); cx.fillStyle = g.c; cx.fill(); cx.strokeStyle = '#f6f3fc'; cx.lineWidth = 2; cx.stroke(); a = b; });
        cx.fillStyle = '#1b1526'; cx.font = "700 30px 'Source Sans 3',sans-serif"; cx.fillText(bdMoney(tot), cX, cY + 6); cx.fillStyle = '#5b6478'; cx.font = "16px 'Source Sans 3',sans-serif"; cx.fillText('film budget', cX, cY + 30);
        var y = cY + R + 50; BDG.forEach(function (g) { cx.fillStyle = g.c; rr(70, y - 14, 16, 16, 3); cx.fill(); cx.textAlign = 'left'; cx.fillStyle = '#1b1526'; cx.font = "700 19px 'Source Sans 3',sans-serif"; cx.fillText(g.n, 98, y); if (g.y) { cx.fillStyle = '#5b6478'; cx.font = "15px 'Source Sans 3',sans-serif"; cx.fillText(g.y, 98, y + 20); }
          cx.textAlign = 'right'; cx.fillStyle = '#1b1526'; cx.font = "700 19px 'Source Sans 3',sans-serif"; cx.fillText(Math.max(1, Math.round(100 * g.v / tot)) + '%', 470, y); cx.fillStyle = '#5b6478'; cx.font = "15px 'Source Sans 3',sans-serif"; cx.fillText(bdMoney(g.v), 470, y + 20); y += g.y ? 54 : 46; }); cx.textAlign = 'center'; }
      function slideSplit() { title('HOW PROFITS ARE SPLIT', HD + 64);
        var eq = function (k, d) { var e = root.querySelector('[data-eq="' + k + '"]'); return e ? +e.textContent || d : d; }, pf = eq('f', 26), pi = eq('i', 24), P = [[50, '#8796ca', 'Creative team', '#1b1526'], [pf, '#33697f', 'Filmmaker equity', '#fff'], [pi, '#6152a0', 'Philanthropy impact', '#fff']];
        var cX = 270, cY = HD + 270, R = 165, a = -Math.PI / 2; P.forEach(function (p) { var b = a + 2 * Math.PI * p[0] / 100, mid = (a + b) / 2; cx.beginPath(); cx.moveTo(cX, cY); cx.arc(cX, cY, R, a, b); cx.closePath(); cx.fillStyle = p[1]; cx.fill(); p.m = mid; a = b; });
        cx.beginPath(); cx.arc(cX, cY, R * 0.38, 0, 7); cx.fillStyle = '#fff'; cx.fill(); cx.fillStyle = '#1b1526'; cx.font = "700 16px 'Source Sans 3',sans-serif"; cx.fillText('Film equity', cX, cY - 3); cx.fillText('profit sharing', cX, cY + 17);
        P.forEach(function (p) { var x = cX + Math.cos(p.m) * R * 0.64, y = cY + Math.sin(p.m) * R * 0.64; cx.fillStyle = p[3]; cx.font = "40px Anton,sans-serif"; cx.fillText(p[0] + '%', x, y + 4); cx.font = "700 14px 'Source Sans 3',sans-serif"; cx.fillText(p[2], x, y + 24); });
        var tx = root.querySelector('.pietx'), ch = tx ? [].slice.call(tx.children) : [], bar = ch[2], note = ch[3], y = cY + R + 50;
        if (bar && note && /so far/i.test((ch[1] || {}).textContent || '')) { cx.textAlign = 'left'; cx.fillStyle = '#1b1526'; cx.font = "700 19px 'Source Sans 3',sans-serif"; cx.fillText('Philanthropy so far', 40, y); y += 14;
          var x = 40, W = 460, bw = bar.getBoundingClientRect().width || 1; [].slice.call(bar.children).forEach(function (s) { var w = W * s.getBoundingClientRect().width / bw, st = getComputedStyle(s); cx.fillStyle = st.backgroundColor; cx.fillRect(x, y, w, 36); cx.fillStyle = st.color; cx.font = "700 15px 'Source Sans 3',sans-serif"; if (w > 40) cx.fillText(s.textContent.trim(), x + 8, y + 24); x += w; });
          y += 64; cx.fillStyle = '#4a4160'; cx.font = "17px 'Source Sans 3',sans-serif"; wrap(note.textContent.trim(), 40, y, 460, 24); }
        cx.textAlign = 'center'; }
      function slideEnd() { title('FULLY TRANSPARENT', 400, 52); cx.fillStyle = '#1b1526'; cx.font = "600 28px 'Source Sans 3',sans-serif"; wrap('Our film aims to be as honest and transparent as Rick Doblin.', 270, 460, 440, 38);
        cx.fillStyle = '#3a3245'; cx.font = "600 21px 'Source Sans 3',sans-serif"; cx.fillText('Learn more at', 270, 600); title('WHATATRIP.COM/IMPACT', 650, 40); }
      function slug() { return money(E).replace('$', '').toLowerCase(); }
      function go() {
        if (!window.MediaRecorder || !cv.captureStream) { m.hidden = false; vt.textContent = 'Sorry, this browser can’t make videos.'; vn.hidden = false; vn.textContent = 'Try the latest Chrome, Safari or Edge.'; cv.hidden = true; return; }
        var type = ['video/mp4;codecs=avc1.42E01E', 'video/mp4;codecs=avc1', 'video/mp4', 'video/webm;codecs=vp9', 'video/webm'].filter(function (t) { return MediaRecorder.isTypeSupported(t); })[0] || '';
        m.hidden = false; cv.hidden = false; vid.hidden = true; va.hidden = true; vn.hidden = false; vn.textContent = 'This takes about 25 seconds.'; vt.textContent = 'Generating your video…'; if (url) { URL.revokeObjectURL(url); url = ''; }
        m.querySelector('.vx').focus();
        Promise.all([getFonts(), getDesert(), document.fonts ? Promise.all([document.fonts.load('40px Anton'), document.fonts.load("700 20px 'Source Sans 3'"), document.fonts.load("600 20px 'Source Sans 3'")]).catch(function () {}) : 0]).then(function (r) {
          if (m.hidden) return; FC = r[0] || ''; var img = r[1];
          cancelAnimationFrame(raf); VID = 1; cur = null; render(sealSt(E)); grabSvg();
          var chunks = [], stream = cv.captureStream(30); rec = new MediaRecorder(stream, type ? { mimeType: type, videoBitsPerSecond: 6e6 } : { videoBitsPerSecond: 6e6 });
          rec.ondataavailable = function (e) { if (e.data && e.data.size) chunks.push(e.data); };
          rec.onstop = function () { var mt = (rec && rec.mimeType) || type || 'video/webm', ext = /mp4/.test(mt) ? 'mp4' : 'webm', bl = new Blob(chunks, { type: mt.split(';')[0] }); url = URL.createObjectURL(bl);
            VID = 0; var z = fullSt(E); z.f1 = 0; z.dr = 1; render(z); rec = null;
            dl.href = url; dl.download = 'what-a-trip-film-model-' + slug() + '.' + ext; vid.src = url; vid.hidden = false; cv.hidden = true; va.hidden = false; vt.textContent = 'Your video is ready';
            link = 'https://www.whatatrip.com/impact?earn=' + slug() + '#numbers'; var enc = encodeURIComponent, PL = 'If WHAT A TRIP: The Rick Doblin Story earns ' + money(E) + ', here’s where the money goes. Follow the money:', XT = 'If @WhataTripFilm earns ' + money(E) + ', here’s where the money goes. Follow the money:';
            var L = { email: 'mailto:?subject=' + enc('Follow the money: WHAT A TRIP') + '&body=' + enc(PL + ' ' + link), sms: 'sms:?&body=' + enc(PL + ' ' + link), whatsapp: 'https://wa.me/?text=' + enc(PL + ' ' + link), facebook: 'https://www.facebook.com/sharer/sharer.php?u=' + enc(link), x: 'https://twitter.com/intent/tweet?text=' + enc(XT) + '&url=' + enc(link), linkedin: 'https://www.linkedin.com/sharing/share-offsite/?url=' + enc(link) };
            vo.querySelectorAll('[data-net]').forEach(function (a) { a.href = L[a.dataset.net]; }); ptxt = PL;
            try { file = new File([bl], dl.download, { type: bl.type }); } catch (e) { file = null; } var cf = !!(file && navigator.canShare && navigator.canShare({ files: [file] })); if (!cf) file = null;
            vsh.textContent = cf ? 'Share video' : 'Download video'; dl.hidden = !cf; m.querySelector('.vf').hidden = !cf; vol.hidden = true; vlk.setAttribute('aria-expanded', 'false'); vn.hidden = false; vn.textContent = cf ? 'Sends the video itself, so it plays right in the chat.' : 'Download it, then attach it in WhatsApp, Messages or Instagram so it plays right in the chat.'; vid.muted = true; vid.loop = true; if (!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches)) { var pp = vid.play(); if (pp && pp.catch) pp.catch(function () {}); } vsh.focus(); };
          var t0 = 0, w0 = performance.now(); (function wait() { if (!rec) return; if (cur || performance.now() - w0 > 3000) { rec.start(250); t0 = performance.now(); loop = requestAnimationFrame(fr); } else loop = requestAnimationFrame(wait); })(); /* start once the first picture is ready, so the clip never opens blank */
          var ph = 0, tPlay = 0, cap = '', SL = [3600, 3600, 3400], tM = 0;
          function fr(now) { if (!rec) return; var t = now - t0; cx.setTransform(K, 0, 0, K, 0, 0); header(img);
            if (ph === 0) { cascade(img); if (t > 1000) { ph = 1; VEND = 0; play(); tPlay = now; } }
            else if (ph === 1) { grabSvg(); var ca = 0; if (VEND) { cap = q('msg').textContent; ca = Math.min(1, (now - VEND) / 500); } cascade(img, cap, ca); if (VEND && now - VEND > 4200 + cap.length * 12) { ph = 2; tM = now; } if (now - tPlay > 25000) { ph = 2; tM = now; } }
            else { var u = now - tM, k = 0; while (k < 2 && u > SL[k]) { u -= SL[k]; k++; } var a = Math.min(1, u / 400); if (k < 2) a = Math.min(a, (SL[k] - u) / 400); cx.globalAlpha = Math.max(0, a); [slideBudget, slideSplit, slideEnd][k](); cx.globalAlpha = 1;
              if (k === 2 && u > SL[2]) { rec.stop(); return; } }
            loop = requestAnimationFrame(fr); }
        });
      }
      vb.addEventListener('click', go);
    })();
    /* a shared link can open the tool at the sender's level: /impact?earn=3m */
    (function () { var mm = location.search.match(/[?&]earn=([^&#]+)/); if (mm) setTimeout(function () { try { var n = parse(decodeURIComponent(mm[1])); if (!isNaN(n) && n > 0) setE(Math.round(n / 1000) * 1000); } catch (e) {} }, 0); })();
    (function () { var ib = root.querySelector('.fminf'), tp = root.querySelector('.fmphtip'); if (!ib || !tp) return; var pin = false;
      function set(on) { if (on) { var out = room(); tp.classList.toggle('out', out); tp.classList.toggle('in', !out); } /* beside the report when there is room, so it covers nothing; otherwise it opens under the row */ tp.classList.toggle('on', on); ib.setAttribute('aria-expanded', on ? 'true' : 'false'); }
      function room() { var r = ib.closest('p').getBoundingClientRect(), w = root.getBoundingClientRect(); return r.left - 44 - 300 >= w.left + 8; }
      ib.addEventListener('mouseenter', function () { if (room()) set(true); }); ib.addEventListener('mouseleave', function () { if (!pin) set(false); }); /* hover only where it opens beside the report; under the row it waits for a click, so nothing jumps */
      ib.addEventListener('focus', function () { if (room()) set(true); }); ib.addEventListener('blur', function () { pin = false; set(false); });
      ib.addEventListener('click', function (e) { e.stopPropagation(); pin = !pin || !tp.classList.contains('on'); set(pin); });
      document.addEventListener('click', function (e) { if (pin && !e.target.closest('.fminf')) { pin = false; set(false); } });
      ib.addEventListener('keydown', function (e) { if (e.key === 'Escape') { pin = false; set(false); } }); })(); /* philanthropy explainer (Nirvan, Dec 18) */
    fm.addEventListener('click', function (e) { if (!e.target.closest('input,.fmctr,.fmhs,.fmreset,.fmbreset,.fmplay,.fmvid,.fmmore,.fmdet,.fminf')) play(); }); /* tapping an explainer only opens its note */
    fm.addEventListener('keydown', function (e) { if (e.target.closest('input,.fmctr,.fmhs,.fmreset,.fmbreset,.fmplay,.fmvid,.fmmore,.fmdet,.fminf')) return; if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); play(); } });
    var st0 = sealSt(E); render(st0); /* ready state: valve closed, tubes empty, until Play or a change */
    /* the profit pipe ends exactly at the lowest stem, so trunk and stems read as one shape */
    var fm4 = root.querySelector('.fm4'), lowSt = root.querySelector('.fs3 .fmst');
    function fitPipe() { if (fm4 && lowSt) pp.style.bottom = Math.max(0, fm4.getBoundingClientRect().bottom - lowSt.getBoundingClientRect().bottom - 1) + 'px';
      /* overflow spillways: each one rises up the outside wall of its chamber, so money only spills on once that chamber is full */
      [[1, 1, 'r'], [2, 2, 'l'], [3, 3, 'r']].forEach(function (c) { var k = ks[c[0]], src = rows[c[1]]; if (!k || !src) return;
        var kr = k.getBoundingClientRect(), sr = src.getBoundingClientRect(), up = Math.max(0, kr.top - sr.top);
        k.style.setProperty('--kx', ((c[2] === 'r' ? sr.right + 9 : sr.left - 9) - kr.left) + 'px'); k.style.setProperty('--up', up + 'px'); KL[c[0]] = up + 30; }); }
    fitPipe(); addEventListener('resize', fitPipe); setTimeout(fitPipe, 600);
    /* the flowing shimmer only runs while the tool is on screen; it plays once on its own the first time */
    if ('IntersectionObserver' in window) {
      var first = true;
      new IntersectionObserver(function (es) { var on = es[0].isIntersecting; card.classList.toggle('fmrun', on); } /* no autoplay on arrival: the tool is already drawn with its projected numbers; Play runs the cascade (Nirvan: nothing should look like it is still loading) */, { threshold: [0, 0.35] }).observe(card);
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
  var BASE = 75000, POOL = { cap: 135000, startRaised: 112770 }, ROUGH = 700000, FINAL = 900000;
  function k(n) { return '$' + Math.round(n / 1000).toLocaleString('en-US') + 'K'; }
  /* Dec 17 (Nirvan): count matched gifts that aren't on Pledge (manual.json match:true), exactly as /donate and /budget do.
     Without them this showed $359K raised when every other page showed $393K. The match stays capped at the $135K pool. */
  var MM = 0, lastP = null, MATCH_T0 = Date.parse('2026-09-27T10:52:00-07:00');
  /* Dec 17 (Nirvan): "Philanthropy so far" shows everything ever given (the donor wall's master list), against the $1.6M philanthropy goal */
  var ALL = 0, NG = 0;
  function showAll() {
    var q = function (sel) { return root.querySelector('[data-imp="' + sel + '"]'); }, goal = ROUGH + FINAL, r = Math.min(ALL, goal), left = goal - r;
    if (q('raised')) { q('raised').style.width = (r / goal * 100).toFixed(1) + '%'; q('raised').textContent = k(ALL) + ' raised'; q('raised').title = k(ALL) + ' given so far'; }
    if (q('rough')) q('rough').style.display = 'none';
    if (q('final')) { q('final').style.width = (left / goal * 100).toFixed(1) + '%'; q('final').textContent = left ? k(left) + ' still to raise' : 'Fully funded'; }
    if (q('note')) q('note').innerHTML = k(ALL) + ' given in ' + NG.toLocaleString('en-US') + ' gifts so far &#183; our philanthropy goal is $1.6M ($700K rough cut + $900K final cut).';
  }
  function show(p) {
    if (typeof p !== 'number' || !isFinite(p) || p < 0) return;
    lastP = p; /* Dec 18 (Nirvan): still to raise = $1.6M minus what the rough-cut campaign has raised, not the all-time total */
    var given = BASE + p + MM;
    var raised = given + Math.max(0, Math.min(given - POOL.startRaised, POOL.cap));
    var all = ROUGH + FINAL, r = Math.min(raised, all);
    var q = function (sel) { return root.querySelector('[data-imp="' + sel + '"]'); };
    var roughLeft = Math.max(0, ROUGH - r), finalLeft = all - Math.max(r, ROUGH);
    if (q('raised')) { q('raised').style.width = (r / all * 100).toFixed(1) + '%'; q('raised').textContent = k(raised); q('raised').title = k(raised) + ' raised'; }
    if (q('rough')) { q('rough').style.width = (roughLeft / all * 100).toFixed(1) + '%'; q('rough').style.display = roughLeft ? 'flex' : 'none'; q('rough').textContent = k(roughLeft); q('rough').title = k(roughLeft) + ' to finish the rough cut'; }
    if (q('final')) { q('final').style.width = (finalLeft / all * 100).toFixed(1) + '%'; q('final').textContent = k(finalLeft); }
  }
  try { var c = JSON.parse(localStorage.getItem('wat-c:pledge') || 'null'); if (c && typeof c.v === 'number') show(c.v); } catch (e) {}
  fetch(PROXY + '?t=' + Date.now(), { cache: 'no-store' }).then(function (r) { return r.json(); })
    .then(function (d) { if (d && typeof d.raised === 'number') show(d.raised); }).catch(function () {});
  fetch('https://raw.githubusercontent.com/nirvanmullick/whatatrip-donor-wall/main/manual.json?t=' + Date.now(), { cache: 'no-store' })
    .then(function (r) { return r.json(); })
    .then(function (d) {
      var t = 0; ((d && d.gifts) || []).forEach(function (g) { var ts = Date.parse(String(g.ts || '').replace(' ', 'T')); if (g.match && ts >= MATCH_T0) t += +g.amount || 0; });
      MM = t; if (lastP != null) show(lastP);
    }).catch(function () {});
})();
</script>'''

html = ('<!-- WHAT A TRIP - /impact page (T.R.U.T.H. Not D.A.R.E. campaign + impact model).\n'
        '     Generated from the design mockup by build_impact.py. Loaded by impact-page/squarespace-loader-block.html.\n'
        '     Direct links: /impact#campaign, /impact#model, /impact#give -->\n'
        + fonts + '\n<style>\n' + css + '\n</style>\n<div id="wat-imp">\n' + body + '\n</div>\n' + js + '\n' + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ways-popups.html'), encoding='utf-8').read())
for k, v in BLOBS.items():
    html = html.replace(k, v)  # also in scripts (Make my video header picture)
open(out, 'w', encoding='utf-8').write(html)
print('wrote', out, len(html))
