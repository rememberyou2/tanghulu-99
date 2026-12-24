"""產生張菀庭老師 Q 版角色：python teacher/build.py
每個動作一個獨立 SVG（idle wave talk cheer think），加上展示頁 index.html。"""
from pathlib import Path
D = Path(__file__).parent
MOODS = {'idle': '站著', 'wave': '打招呼', 'talk': '說話', 'cheer': '歡呼', 'think': '想一想'}

CSS = '''
.zwt *{transform-box:view-box}
.zwt .all{transform-origin:110px 246px;animation:zwt-breathe 3s ease-in-out infinite}
.zwt .head{transform-origin:100px 150px;animation:zwt-tilt 5s ease-in-out infinite}
.zwt .hair{transform-origin:100px 60px;animation:zwt-tilt 5s ease-in-out -.5s infinite}
.zwt .eyes{transform-origin:100px 109px;animation:zwt-blink 4s infinite}
.zwt .upR{transform-origin:138px 168px}
.zwt .stick{transform-origin:156px 187px;animation:zwt-stick 3s ease-in-out infinite}
.zwt .upL{transform-origin:64px 168px;animation:zwt-swing 3s ease-in-out infinite}
.zwt .foreL{transform-origin:61px 189px;transform:rotate(-6deg)}
.zwt .handL{transform-origin:61px 209px}
.zwt .smile,.zwt .open,.zwt .hmm,.zwt .q,.zwt .stars{display:none}
.zwt.idle .open,.zwt.wave .open,.zwt.talk .open,.zwt.cheer .open,.zwt.think .hmm,.zwt.think .q,.zwt.cheer .stars{display:inline}
.zwt .open{transform-origin:100px 129px}
/* 左手：肩膀 upL → 手肘 foreL → 手腕 handL，角度會疊加 */
.zwt.wave .upL{animation:zwt-w1 1s ease-in-out infinite alternate}
.zwt.wave .foreL{animation:zwt-w2 .5s ease-in-out infinite alternate}
.zwt.wave .handL{animation:zwt-w3 .5s ease-in-out .08s infinite alternate}
.zwt.talk .open{animation:zwt-talk .36s ease-in-out infinite alternate}
.zwt.talk .upL{animation:zwt-t1 1.8s ease-in-out infinite alternate}
.zwt.talk .foreL{animation:zwt-t2 .9s ease-in-out infinite alternate}
.zwt.cheer .all{animation:zwt-jump .7s ease-in-out infinite}
.zwt.cheer .upL{animation:zwt-c1 .7s ease-in-out infinite}
.zwt.cheer .foreL{transform:rotate(28deg)}
.zwt.cheer .upR{animation:zwt-c2 .7s ease-in-out infinite}
.zwt.cheer .stick{animation:zwt-c3 .7s ease-in-out infinite}
.zwt.think .upL{animation:none;transform:translate(2px,-3px) rotate(8deg)}
.zwt.think .foreL{animation:zwt-chin 1.6s ease-in-out infinite alternate}
.zwt.cheer .stars{animation:zwt-pop .7s ease-in-out infinite}
.zwt.think .head,.zwt.think .hair{animation:none;transform:rotate(5deg)}
.zwt.think .pupil{transform:translate(2px,-4px)}
.zwt.think .q{animation:zwt-float 1.6s ease-in-out infinite alternate}
@keyframes zwt-breathe{50%{transform:scale(1.008,1.018)}}
@keyframes zwt-tilt{0%,100%{transform:rotate(-1.500deg)}50%{transform:rotate(1.500deg)}}
@keyframes zwt-blink{0%,93%,100%{transform:scaleY(1)}96%{transform:scaleY(.1)}}
@keyframes zwt-stick{0%,100%{transform:rotate(-2deg)}50%{transform:rotate(3deg)}}
@keyframes zwt-swing{0%,100%{transform:rotate(5deg)}50%{transform:rotate(10deg)}}
@keyframes zwt-w1{from{transform:rotate(66deg)}to{transform:rotate(74deg)}}
@keyframes zwt-w2{from{transform:rotate(62deg)}to{transform:rotate(94deg)}}
@keyframes zwt-w3{from{transform:rotate(-10deg)}to{transform:rotate(14deg)}}
@keyframes zwt-t1{from{transform:rotate(18deg)}to{transform:rotate(30deg)}}
@keyframes zwt-t2{from{transform:rotate(72deg)}to{transform:rotate(102deg)}}
@keyframes zwt-c1{0%,100%{transform:rotate(112deg)}50%{transform:rotate(134deg)}}
@keyframes zwt-c2{0%,100%{transform:rotate(-4deg)}50%{transform:rotate(-24deg)}}
@keyframes zwt-c3{0%,100%{transform:rotate(4deg)}50%{transform:rotate(27deg)}}
@keyframes zwt-chin{from{transform:rotate(-152deg) scaleY(1.35)}to{transform:rotate(-148deg) scaleY(1.35)}}
@keyframes zwt-talk{from{transform:scaleY(.35)}to{transform:scaleY(1)}}
@keyframes zwt-jump{0%,100%{transform:scale(1.03,.96)}50%{transform:translateY(-16px)}}
@keyframes zwt-pop{0%,100%{opacity:.35}50%{opacity:1}}
@keyframes zwt-float{to{transform:translateY(-6px)}}
@media(prefers-reduced-motion:reduce){.zwt *{animation:none!important}.zwt.wave .upL{transform:rotate(70deg)}.zwt.wave .foreL{transform:rotate(85deg)}.zwt.talk .upL{transform:rotate(22deg)}.zwt.talk .foreL{transform:rotate(85deg)}.zwt.cheer .upL{transform:rotate(125deg)}.zwt.think .foreL{transform:rotate(-150deg) scaleY(1.35)}}
'''
star = lambda x, y: f'<path transform="translate({x} {y})" d="M0-10L3-3L10-2L5 3L6 10L0 6L-6 10L-5 3L-10-2L-3-3z"/>'
BODY = '''<defs><pattern id="zwt-plaid" width="12" height="12" patternUnits="userSpaceOnUse"><path d="M0 0h12v12H0z" fill="#2b2a33"/><path d="M0 3h12M3 0v12" stroke="#8d8a96" stroke-width="1.5"/></pattern></defs>
<g class="all">
<path class="hair" d="M36 92C24 12 176 12 164 92C166 130 172 164 162 194Q150 202 138 194H62Q50 202 38 194C28 164 34 130 36 92z" fill="#2e1c1a"/>
<path d="M78 214h16v24H78zM106 214h16v24h-16z" fill="#ffd9bd"/><path d="M72 246q0-11 10-11h12v11zM128 246q0-11-10-11h-12v11z" fill="#3b0d18"/>
<path d="M68 194H132L136 224H103L100 212L97 224H64z" fill="url(#zwt-plaid)"/>
<path d="M70 154Q100 144 130 154L149 170L139 184L133 179V201H67V179L58 170z" fill="#1c5560"/><path d="M122 152L130 154L149 170L139 184L133 179V201H120z" fill="#133f48"/>
<path d="M86 148Q100 166 114 148z" fill="#ffd9bd"/>
<g class="head">
<path d="M44 98C44 56 156 56 156 98C156 136 130 152 100 152S44 136 44 98z" fill="#ffe2cb"/>
<path d="M40 112C32 30 168 30 160 112C154 98 146 84 120 62C104 82 66 84 52 88C46 96 44 104 40 112z" fill="#3d2723"/>
<path d="M44 96Q34 140 48 186M156 96Q166 140 152 186" fill="none" stroke="#3d2723" stroke-width="13" stroke-linecap="round"/>
<path d="M66 56Q86 42 110 45" fill="none" stroke="#7a5348" stroke-width="6" stroke-linecap="round"/>
<g class="eyes"><g class="pupil"><ellipse cx="76" cy="109" rx="6.5" ry="9" fill="#2a1210"/><ellipse cx="124" cy="109" rx="6.5" ry="9" fill="#2a1210"/><circle cx="78.5" cy="105" r="2.8" fill="#fff"/><circle cx="126.5" cy="105" r="2.8" fill="#fff"/></g></g>
<g fill="none" stroke="#4a2f38" stroke-width="4"><rect x="57" y="94" width="37" height="30" rx="12"/><rect x="106" y="94" width="37" height="30" rx="12"/><path d="M94 106q6-5 12 0M57 104l-9-3M143 104l9-3"/></g>
<ellipse cx="62" cy="131" rx="8" ry="5" fill="#ff9d94"/><ellipse cx="138" cy="131" rx="8" ry="5" fill="#ff9d94"/>
<path class="open" d="M89 129h22c0 16-22 16-22 0z" fill="#b51d2c"/><path class="hmm" d="M95 133q6 2 11-1" fill="none" stroke="#b51d2c" stroke-width="4" stroke-linecap="round"/>
</g>
<g class="upR"><g class="stick"><path d="M186 198V72" stroke="#c98f4e" stroke-width="5" stroke-linecap="round"/><g fill="#d6202f"><circle cx="186" cy="140" r="13"/><circle cx="186" cy="116" r="13"/><circle cx="186" cy="92" r="13"/></g><g fill="#ffd9d4"><circle cx="182" cy="135" r="3"/><circle cx="182" cy="111" r="3"/><circle cx="182" cy="87" r="3"/></g><path d="M156 187L182 170" stroke="#ffd9bd" stroke-width="11.5" stroke-linecap="round" fill="none"/><circle cx="185" cy="168" r="8.5" fill="#ffd9bd"/><path d="M181 165h9M181 170h9" stroke="#eab690" stroke-width="1.8" stroke-linecap="round"/></g><path d="M138 168L156 187" stroke="#ffd9bd" stroke-width="11.5" stroke-linecap="round" fill="none"/><path d="M137 167L146 177" stroke="#133f48" stroke-width="19" stroke-linecap="round"/></g>
<g class="upL"><g class="foreL"><path d="M61 189V209" stroke="#ffd9bd" stroke-width="11.5" stroke-linecap="round" fill="none"/><g class="handL"><path d="M63 210l7 4" stroke="#ffd9bd" stroke-width="6" stroke-linecap="round"/><ellipse cx="61" cy="214" rx="8" ry="9" fill="#ffd9bd"/></g></g><path d="M64 168L61 189" stroke="#ffd9bd" stroke-width="11.5" stroke-linecap="round" fill="none"/><path d="M64 167L62 179" stroke="#1c5560" stroke-width="19" stroke-linecap="round"/></g>
</g>
<g class="stars" fill="#ff8a3c">''' + star(20, 60) + star(38, 22) + star(168, 26) + '''</g>
<path class="q" d="M170 34q0-13 12-13t12 11q0 8-8 11q-4 2-4 8M182 61v.5" fill="none" stroke="#1c5560" stroke-width="7" stroke-linecap="round"/>'''

def svg(mood, extra=''):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" class="zwt {mood}" viewBox="0 0 220 252" role="img" '
            f'aria-label="張菀庭老師的 Q 版角色，長頭髮、戴眼鏡"{extra}><style>{CSS}</style>{BODY}</svg>')

PAGE = '''<!DOCTYPE html>
<html lang="zh-Hant-TW"><head><meta charset="utf-8"><title>張菀庭老師 Q 版角色</title>
<meta name="claude:search" content="張菀庭老師的 Q 版動畫角色，可重複使用的 SVG 素材。長頭髮、眼鏡、深藍綠色短袖、格子短褲，拿著糖葫蘆。有站著、打招呼、說話、歡呼、想一想五種動作，可以切換並複製 SVG。Animated chibi teacher mascot.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Huninn&display=swap">
<style>
:root{color-scheme:light dark;--bg:light-dark(#ffcf33,#8a3a4c);--ink:light-dark(#3b0d18,#fff3e4)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box}html,body{height:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:18px/1.5 Huninn,"PingFang TC","Microsoft JhengHei",sans-serif}
main{min-height:100%;padding:20px 16px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;text-align:center}
h1{margin:0;font-size:34px;line-height:1.1}
#stage svg{display:block;height:min(56vh,480px);max-width:100%}
.row{display:flex;flex-wrap:wrap;gap:10px;justify-content:center}
button{font:inherit;min-height:48px;padding:8px 18px;border:2px solid currentColor;border-radius:14px;background:none;color:inherit;cursor:pointer}
button[aria-pressed=true]{background:#d6202f;border-color:#d6202f;color:#fff}
button:focus-visible{outline:4px solid light-dark(#1c5560,#fff);outline-offset:2px}
</style></head><body><main>
<h1>張菀庭 老師</h1>
<div id="stage">__SVG__</div>
<div class="row" id="moods">__BTN__</div>
<div class="row"><button id="copy">複製這個動作的 SVG</button><span id="msg" role="status"></span></div>
</main><script>
{const c=document.querySelector('#stage svg'),m=document.getElementById('msg');
document.getElementById('moods').onclick=e=>{const b=e.target.closest('button');if(!b)return;c.setAttribute('class','zwt '+b.dataset.m);m.textContent='';for(const x of b.parentNode.children)x.setAttribute('aria-pressed',x==b)};
document.getElementById('copy').onclick=async()=>{try{await navigator.clipboard.writeText(new XMLSerializer().serializeToString(c));m.textContent='已複製'}catch{m.textContent='這個瀏覽器不能複製'}}}
</script></body></html>'''

for m in MOODS:
    (D / f'{m}.svg').write_text(svg(m), encoding='utf-8', newline='\n')
btn = ''.join(f'<button data-m="{m}" aria-pressed="{str(m == "wave").lower()}">{t}</button>' for m, t in MOODS.items())
(D / 'index.html').write_text(PAGE.replace('__SVG__', svg('wave')).replace('__BTN__', btn), encoding='utf-8', newline='\n')
