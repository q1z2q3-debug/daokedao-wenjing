# -*- coding: utf-8 -*-
"""WJ001《第一回 元年 除相坐》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　筆</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M126 272 L122 196 M134 272 L130 196" stroke-width="0.26"/>
      <path d="M126 272 L134 272" stroke-width="0.16"/>
      <path d="M122 196 Q120 186 126 174" stroke-width="0.26"/>
      <path d="M130 196 Q132 186 128 172" stroke-width="0.26"/>
      <path d="M126 174 L128 168" stroke-width="0.14"/>
      <path d="M122 200 L134 200" stroke-width="0.05"/>
      <path d="M104 274 L156 274" stroke-width="0.18"/>
      <path d="M112 268 Q118 264 124 268" stroke-width="0.04"/>
      <path d="M136 268 Q142 264 148 268" stroke-width="0.04"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">新筆的毫硬　起頭重　收尾輕</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">重的地方是墨多　輕的地方是手快</text>
    <text x="141" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一支新笔</text>
    <text x="141" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">墨是現磨的　磨一錠要一炷香</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　簡</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M318 178 L394 174 L392 272 L316 276 Z" stroke-width="0.3"/>
      <path d="M326 190 L386 187 M326 200 L386 198 M326 210 L380 208 M326 220 L386 218 M326 230 L384 228 M326 240 L378 238 M326 250 L386 248" stroke-width="0.04"/>
      <path d="M340 196 L348 195 L354 199 M340 214 L352 213 M342 226 L356 225" stroke-width="0.05"/>
      <path d="M346 196 L350 190 M352 202 L356 196" stroke-width="0.03"/>
      <path d="M330 260 L338 259 M350 262 L358 260" stroke-width="0.05"/>
      <path d="M306 274 L404 270" stroke-width="0.08"/>
    </g>
    <text x="384" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">第二層　第四束　第三片</text>
    <text x="384" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">片上有六個字</text>
    <text x="384" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一片写着六个字的简</text>
    <text x="384" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">收帑相坐　收最重</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　封</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M566 186 L588 184 L590 234 L568 236 Z" stroke-width="0.22"/>
      <path d="M610 184 L632 186 L634 236 L612 234 Z" stroke-width="0.22"/>
      <path d="M588 200 L612 201" stroke-width="0.16"/>
      <path d="M586 218 L614 219" stroke-width="0.16"/>
      <path d="M590 206 Q600 200 612 206 Q612 228 600 232 Q588 228 590 206" stroke-width="0.2"/>
      <path d="M594 208 L606 208 M594 214 L604 214 M594 220 L602 220" stroke-width="0.03"/>
      <path d="M596 230 L598 240" stroke-width="0.03"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">泥壓上去　手一按　印就歪一點</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">歪一點　說明是手按的</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一只压歪了印的封泥</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">手按的印　有人認</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第一回　名物三事：一支新笔、一片六个字的简、一只压歪的封泥
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　榜</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 282 L238 282" stroke-width="0.14"/>
      <path d="M78 172 L184 172 L184 276 L78 276 Z" stroke-width="0.3"/>
      <path d="M86 182 L176 182 M86 192 L172 192 M86 202 L164 202 M86 212 L176 212 M86 222 L170 222" stroke-width="0.05"/>
      <path d="M96 186 L104 185 L108 190 M116 186 L120 194" stroke-width="0.06"/>
      <path d="M86 236 L176 236 M86 246 L168 246 M86 256 L176 256" stroke-width="0.03"/>
      <path d="M74 168 L188 168" stroke-width="0.16"/>
      <path d="M78 172 L74 168 M184 172 L188 168" stroke-width="0.06"/>
    </g>
    <text x="131" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">榜掛城門裡側　先辦事　再看見</text>
    <text x="131" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">「赦」字大　「天下」兩個字小</text>
    <text x="131" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">城门里侧一片榜</text>
    <text x="131" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">讀榜的一人　聽的一群</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　席</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M278 282 L486 282" stroke-width="0.14"/>
      <path d="M300 208 L318 208 Q322 208 322 212 L322 274 Q322 278 318 278 L300 278 Q296 278 296 274 L296 212 Q296 208 300 208" stroke-width="0.26"/>
      <path d="M300 216 L318 216 M300 232 L318 232 M300 248 L318 248 M300 264 L318 264" stroke-width="0.05"/>
      <path d="M348 212 L366 212 Q370 212 370 216 L370 274 Q370 278 366 278 L348 278 Q344 278 344 274 L344 216 Q344 212 348 212" stroke-width="0.26"/>
      <path d="M348 220 L366 220 M348 236 L366 236 M348 252 L366 252 M348 268 L366 268" stroke-width="0.05"/>
      <path d="M396 222 L414 222 Q418 222 418 226 L418 274 Q418 278 414 278 L396 278 Q392 278 392 274 L392 226 Q392 222 396 222" stroke-width="0.1"/>
      <path d="M296 286 L424 286" stroke-width="0.04"/>
    </g>
    <text x="384" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">三格是三個位置　位置空著</text>
    <text x="384" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">席捲起來　靠牆放</text>
    <text x="384" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">狱中卷起的三张席</text>
    <text x="384" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">空的那一格　比死人還難填</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　環</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 282 L724 282" stroke-width="0.14"/>
      <path d="M556 180 L680 180 L680 276 L556 276 Z" stroke-width="0.3"/>
      <path d="M556 228 L680 228" stroke-width="0.1"/>
      <path d="M618 180 L618 276" stroke-width="0.06"/>
      <path d="M596 222 L600 212 Q608 202 616 212 L620 222" stroke-width="0.24"/>
      <path d="M598 222 Q608 228 620 222" stroke-width="0.1"/>
      <path d="M604 210 Q608 204 612 210" stroke-width="0.05"/>
      <path d="M566 268 L600 268" stroke-width="0.04"/>
      <path d="M560 240 Q566 236 572 240" stroke-width="0.03"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">門沒有封　是因為不必封了</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">不必封的門　環上還掛著昨日的灰</text>
    <text x="618" y="306" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一只挂着旧灰的门环</text>
    <text x="618" y="326" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">門裡的人在數碗　五隻　數兩遍</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第一回　義理三事：城门里侧的榜、狱中卷起的三张席、挂着旧灰的门环
</div>
</div>
"""


def a():
    return page("笔简封", "卷一 露台　第一回　筆　簡　封", A_HTML, height=600, tip="三格：新笔·六个字的简·压歪的封泥")


def b():
    return page("榜席环", "卷一 露台　第一回　榜　席　環", B_HTML, height=600, tip="三格：城门榜·狱中席·旧灰门环")


FIGS = {"lu001-a-sanwu": a, "lu001-b-sanshi": b}
