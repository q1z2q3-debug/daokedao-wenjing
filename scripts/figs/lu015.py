# -*- coding: utf-8 -*-
"""WJ015《第十五回 睢阳 梁王守》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　垛口</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M62 212 L220 212 L220 272 L62 272 Z" stroke-width="0.3"/>
      <path d="M62 230 L220 230" stroke-width="0.05"/>
      <path d="M62 250 L220 250" stroke-width="0.05"/>
      <path d="M104 212 L104 230 M158 230 L158 250 M116 250 L116 272" stroke-width="0.03"/>
      <path d="M62 212 L62 187 L88 188 L88 212" stroke-width="0.28"/>
      <path d="M100 212 L100 187 L126 188 L126 212" stroke-width="0.28"/>
      <path d="M138 212 L138 187 L164 188 L164 212" stroke-width="0.28"/>
      <path d="M176 212 L176 187 L202 188 L202 212" stroke-width="0.28"/>
      <circle cx="75" cy="199" r="2.2" stroke-width="0.12"/>
      <circle cx="151" cy="199" r="2.2" stroke-width="0.12"/>
      <path d="M70 192 L80 192 M146 192 L156 192" stroke-width="0.04"/>
      <path d="M204 212 L220 212" stroke-width="0.2"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">垛口三步一　口广一尺</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">口者容一肩　肩过则矢过</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一枚城墙的垛口</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">守四面者　其实是守每一垛</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　门闩</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M318 258 L344 258 L344 272 L318 272 Z" stroke-width="0.22"/>
      <path d="M416 258 L442 258 L442 272 L416 272 Z" stroke-width="0.22"/>
      <path d="M330 236 L434 236 L434 250 L330 250 Z" stroke-width="0.34"/>
      <path d="M318 238 L330 238 L330 248 L318 248" stroke-width="0.26"/>
      <path d="M434 238 L446 238 L446 248 L434 248" stroke-width="0.26"/>
      <path d="M338 240 L338 246 M352 239 L352 247 M368 240 L368 246 M382 239 L382 247 M398 240 L398 246 M412 239 L412 247" stroke-width="0.04"/>
      <path d="M418 222 L432 222 L432 258 L418 258 Z" stroke-width="0.24"/>
      <path d="M418 238 L432 238" stroke-width="0.08"/>
      <path d="M420 226 L430 226" stroke-width="0.04"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">闩三　二横一纵</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">木二尺　手可握</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一副城门的三闩</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一断二在　门不即失</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　夜柝</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M588 206 Q584 206 584 210 L584 248 Q584 254 590 254 L646 254 Q652 254 652 248 L652 210 Q652 206 648 206 Z" stroke-width="0.32"/>
      <path d="M594 214 Q592 214 592 217 L592 243 Q592 247 597 247 L639 247 Q644 247 644 243 L644 217 Q644 214 642 214 Z" stroke-width="0.14"/>
      <path d="M606 221 L630 221 L630 229 L606 229 Z" stroke-width="0.1"/>
      <path d="M584 228 L570 228 L570 238 L584 238" stroke-width="0.24"/>
      <path d="M650 252 L690 232" stroke-width="0.22"/>
      <path d="M664 251 L670 248 M676 244 L682 241" stroke-width="0.04"/>
      <path d="M652 256 L656 254" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">柝声三　一缓二急</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">缓者警　急者战</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一只守夜的柝</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">夜不举烽　以声相续</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十五回　名物三事：一枚城墙的垛口、一副城门的三闩、一只守夜的柝
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　砖</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M120 226 L188 226 L188 264 L120 264 Z" stroke-width="0.3"/>
      <path d="M120 226 L130 214 L196 214 L188 226" stroke-width="0.26"/>
      <path d="M188 226 L196 214 L196 252 L188 264" stroke-width="0.2"/>
      <path d="M127 238 Q129 244 127 250 M136 236 Q138 243 136 250 M145 238 Q147 244 145 251 M154 236 Q156 243 154 250 M163 238 Q165 244 163 251 M172 236 Q174 243 172 250 M181 238 Q183 244 181 251" stroke-width="0.06"/>
      <path d="M124 256 Q130 258 136 256 Q142 254 148 256 Q154 258 160 256 Q166 254 172 256 Q178 258 184 256" stroke-width="0.04"/>
      <path d="M130 214 L130 226" stroke-width="0.06"/>
      <path d="M120 226 L120 264" stroke-width="0.34"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一块砖　不值一钱</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">砖的位置　值一国</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一块城砖</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">物之价在物　物之用在位</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　灰</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1" transform="translate(-246 0)">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M596 208 Q596 200 606 200 L646 200 Q656 200 656 208 Q664 240 652 258 Q648 266 638 266 L614 266 Q604 266 600 258 Q588 240 596 208 Z" stroke-width="0.3"/>
      <path d="M594 204 L658 204" stroke-width="0.24"/>
      <path d="M600 206 L598 210 M652 206 L654 210" stroke-width="0.06"/>
      <path d="M598 228 Q626 236 654 228" stroke-width="0.05"/>
      <path d="M598 246 Q626 252 654 246" stroke-width="0.05"/>
      <path d="M528 272 Q544 244 560 272" stroke-width="0.26"/>
      <path d="M544 262 L556 262 M534 268 L570 268 M552 252 L560 252 M536 256 L544 256" stroke-width="0.05"/>
      <path d="M564 250 L570 246 M528 272 L560 272" stroke-width="0.04"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">灰是石灰　不烧人</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">只迷人目　目迷则不能登</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一罐守城的灰</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">灰不出城　只从城上落</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　版筑</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M540 200 L700 200 L700 272 L540 272" stroke-width="0.3"/>
      <path d="M540 211 Q570 209 600 211 Q630 213 660 211 Q680 209 700 211" stroke-width="0.1"/>
      <path d="M540 222 Q572 224 604 222 Q636 220 668 222 Q684 224 700 222" stroke-width="0.1"/>
      <path d="M540 233 Q568 231 596 233 Q624 235 652 233 Q676 231 700 233" stroke-width="0.1"/>
      <path d="M540 244 Q574 246 608 244 Q642 242 676 244 L700 244" stroke-width="0.1"/>
      <path d="M540 258 Q570 256 600 258 Q630 260 660 258 Q680 256 700 258" stroke-width="0.1"/>
      <path d="M600 200 L600 272 M660 200 L660 272" stroke-width="0.04"/>
      <ellipse cx="566" cy="226" rx="3.4" ry="1.4" stroke-width="0.1"/>
      <ellipse cx="620" cy="226" rx="3.4" ry="1.4" stroke-width="0.1"/>
      <ellipse cx="676" cy="226" rx="3.4" ry="1.4" stroke-width="0.1"/>
      <ellipse cx="592" cy="254" rx="3.4" ry="1.4" stroke-width="0.1"/>
      <ellipse cx="648" cy="254" rx="3.4" ry="1.4" stroke-width="0.1"/>
      <path d="M544 200 L544 272" stroke-width="0.32"/>
      <path d="M546 196 L546 272" stroke-width="0.1"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">版筑之土　层层相压</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">土不贵　土在则墙在</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一段夯土的版筑痕</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">墙在　则界在</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十五回　义理三事：一块城砖、一罐守城的灰、一段夯土的版筑痕
</div>
</div>
"""


def a():
    return page("垛闩柝", "卷二 東市　第十五回　垛口　門闩　夜柝", A_HTML, height=600, tip="三格：垛口·门闩·夜柝")


def b():
    return page("砖灰土", "卷二 東市　第十五回　磚　灰　版築", B_HTML, height=600, tip="三格：一块砖·一罐灰·版筑土")


FIGS = {"lu015-a-sanwu": a, "lu015-b-sanshi": b}
