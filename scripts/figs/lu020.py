# -*- coding: utf-8 -*-
"""WJ020《第二十回 后元》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　冠</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M120 238 L120 212 L132 206 L164 222 L164 238 Z" stroke-width="0.3"/>
      <path d="M124 216 L160 230 M126 226 L160 238 M128 206 L164 216" stroke-width="0.1"/>
      <path d="M120 238 L164 238" stroke-width="0.24"/>
      <path d="M116 238 L116 254 L168 254 L168 238" stroke-width="0.26"/>
      <path d="M116 246 L168 246" stroke-width="0.06"/>
      <path d="M118 254 L118 270 M166 254 L166 270" stroke-width="0.12"/>
      <path d="M120 260 L120 272 M164 260 L164 272" stroke-width="0.18"/>
      <path d="M110 248 Q106 260 112 270" stroke-width="0.1"/>
      <path d="M176 248 Q180 260 174 270" stroke-width="0.1"/>
      <path d="M126 254 L126 268 M136 254 L136 268 M146 254 L146 268 M156 254 L156 268" stroke-width="0.04"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">三加而後　冠者成人</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">成人者　可以主國</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一顶冠</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">正月甲寅　皇太子冠</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　遺詔</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M348 202 L412 202 L412 268 L348 268 Z" stroke-width="0.3"/>
      <path d="M352 206 L408 206 L408 264 L352 264 Z" stroke-width="0.08"/>
      <path d="M356 214 L404 214 M356 222 L400 222 M356 230 L404 230 M356 238 L396 238 M356 246 L404 246 M356 254 L392 254" stroke-width="0.05"/>
      <path d="M368 198 Q380 190 392 198" stroke-width="0.12"/>
      <path d="M374 198 L374 206 M386 198 L386 206" stroke-width="0.1"/>
      <g stroke="#8C2E23" stroke-width="0.16">
        <path d="M372 196 L388 196 L388 210 L372 210 Z"/>
        <path d="M376 200 L384 200 M376 205 L384 205"/>
      </g>
      <path d="M352 226 L356 226 M404 226 L408 226" stroke-width="0.1"/>
      <path d="M346 268 L346 272 M414 268 L414 272" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">死而後出　一紙及天下</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">不待新主之命　故不可改</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一纸遗诏</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">赐爵一级　户百钱　出宫人</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　半兩</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <circle cx="594" cy="238" r="26" stroke-width="0.22"/>
      <circle cx="594" cy="238" r="7" stroke-width="0.14"/>
      <path d="M586 238 L602 238 M594 230 L594 246" stroke-width="0.08"/>
      <circle cx="648" cy="244" r="24" stroke-width="0.3"/>
      <circle cx="648" cy="244" r="6.5" stroke-width="0.16"/>
      <path d="M641 244 L655 244 M648 237 L648 251" stroke-width="0.1"/>
      <path d="M628 232 L632 228 M664 260 L668 256" stroke-width="0.06"/>
      <path d="M620 244 Q620 262 636 264" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一戶百錢　不別貧富</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">自上出　非取於下</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一枚半两</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">數定則吏不得增　民不疑</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第二十回　名物三事：一顶冠、一纸遗诏、一枚半两
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　赤日</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <circle cx="141" cy="238" r="30" stroke-width="0.32"/>
      <path d="M116 218 L166 254 M116 230 L166 266 M118 244 L162 272 M132 210 L170 240 M150 206 L174 224" stroke-width="0.1"/>
      <path d="M111 238 L171 238 M141 208 L141 268" stroke-width="0.04"/>
      <path d="M141 208 C 150 208 158 220 160 238 C 158 256 150 268 141 268" stroke-width="0.12"/>
      <circle cx="141" cy="238" r="30" stroke="#8C2E23" stroke-width="0.1" stroke-dasharray="2 3"/>
      <text x="141" y="246" text-anchor="middle" font-size="7" fill="#8C2E23" stroke="none">五日</text>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">日月皆赤　五日</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">色在空　不可以手承</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一轮赤日</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">史書之　不釋之</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　太微</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M300 214 L460 214 M300 214 L300 262 M460 214 L460 262 M300 262 L460 262" stroke-width="0.1" stroke-dasharray="3 3"/>
      <path d="M300 214 L306 226 L300 238" stroke-width="0.05"/>
      <circle cx="330" cy="228" r="2.6" stroke-width="0.16"/>
      <circle cx="352" cy="222" r="2.6" stroke-width="0.16"/>
      <circle cx="380" cy="220" r="3.4" stroke-width="0.22"/>
      <circle cx="408" cy="224" r="2.6" stroke-width="0.16"/>
      <circle cx="432" cy="232" r="2.6" stroke-width="0.16"/>
      <path d="M326 226 L356 220 M404 222 L434 230" stroke-width="0.04"/>
      <path d="M380 220 L380 208 M380 232 L380 244" stroke-width="0.03"/>
      <path d="M474 244 Q486 226 478 210 Q470 196 480 186" stroke-width="0.08" stroke-dasharray="2 3"/>
      <circle cx="474" cy="244" r="2.2" stroke-width="0.12"/>
      <path d="M300 250 L304 246 M456 250 L460 246" stroke-width="0.03"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">五星逆行　守太微</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">守者不去　久之而人習</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一垣太微</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">天之數與人之日　史並書之</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　宮門</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M546 272 L546 216 L690 216 L690 272" stroke-width="0.28"/>
      <path d="M540 216 L696 216 L696 208 L540 208 Z" stroke-width="0.2"/>
      <path d="M552 216 L552 272 M566 216 L566 272 M670 216 L670 272 M684 216 L684 272" stroke-width="0.06"/>
      <path d="M568 268 L568 228 L614 236 L614 268" stroke-width="0.24"/>
      <path d="M668 268 L668 228 L622 236 L622 268" stroke-width="0.24"/>
      <path d="M574 252 L608 258 M574 264 L608 268" stroke-width="0.04"/>
      <path d="M662 252 L628 258 M662 264 L628 268" stroke-width="0.04"/>
      <path d="M566 272 L562 266 M670 272 L674 266" stroke-width="0.08"/>
      <path d="M540 272 L528 276 M696 272 L708 276" stroke-width="0.08"/>
      <path d="M586 272 L586 264 M624 272 L624 264" stroke-width="0.05"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">門開　人出　歸其家</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">門不閉　而無人入</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一扇宫门</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">出宮人　復無所與</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第二十回　义理三事：一轮赤日、一垣太微、一扇宫门
</div>
</div>
"""


def a():
    return page("冠詔錢", "卷二 東市　第二十回　冠　遺詔　半兩", A_HTML, height=600, tip="三格：冠·遗诏·半两")


def b():
    return page("日垣門", "卷二 東市　第二十回　赤日　太微　宮門", B_HTML, height=600, tip="三格：赤日·太微·宫门")


FIGS = {"lu020-a-sanwu": a, "lu020-b-sanshi": b}
