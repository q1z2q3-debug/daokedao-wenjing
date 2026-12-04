# -*- coding: utf-8 -*-
"""WJ014《第十四回 東市 斬錯》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　冠帶</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M114 230 L112 214 Q112 202 141 198 Q170 202 170 214 L168 230 L168 236 L114 236 Z" stroke-width="0.3"/>
      <path d="M106 236 L176 236 L176 246 L106 246 Z" stroke-width="0.24"/>
      <path d="M120 216 Q120 205 141 201 Q162 205 162 216" stroke-width="0.1"/>
      <path d="M126 213 Q128 207 141 204 Q154 207 156 213" stroke-width="0.05"/>
      <path d="M116 208 L120 216 M166 208 L162 216" stroke-width="0.05"/>
      <path d="M100 254 L180 254 L180 264 L100 264 Z" stroke-width="0.28"/>
      <path d="M102 259 L178 259" stroke-width="0.12" stroke="#8C2E23"/>
      <path d="M170 251 L182 251 L182 267 L170 267 Z" stroke-width="0.2"/>
      <path d="M176 258 L178 262" stroke-width="0.04"/>
      <path d="M114 232 L114 236 M166 232 L166 236" stroke-width="0.04"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">冠三梁　衣皂　带朱</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">带上一线朱　行则动</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一件朝衣的冠带</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">位在衣上　不在人上</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　車</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <circle cx="330" cy="236" r="24" stroke-width="0.3"/>
      <circle cx="330" cy="236" r="5" stroke-width="0.22"/>
      <path d="M330 212 L330 260 M306 236 L354 236 M313 219 L347 253 M313 253 L347 219" stroke-width="0.14"/>
      <path d="M448 240 L344 240" stroke-width="0.26"/>
      <circle cx="440" cy="238" r="16" stroke-width="0.24"/>
      <circle cx="440" cy="238" r="4" stroke-width="0.14"/>
      <path d="M440 222 L440 254 M424 238 L456 238" stroke-width="0.1"/>
      <path d="M338 200 L448 196 L448 216 L338 220 Z" stroke-width="0.28"/>
      <path d="M342 204 L444 200 M342 210 L444 206" stroke-width="0.05"/>
      <path d="M344 200 L344 196 M400 198 L400 194 M446 196 L446 192" stroke-width="0.12"/>
      <path d="M338 220 L300 216 L300 212" stroke-width="0.2"/>
      <path d="M300 216 L292 214" stroke-width="0.12"/>
      <path d="M350 214 L352 220 M390 213 L392 219 M430 212 L432 218" stroke-width="0.04"/>
      <path d="M340 198 Q370 196 400 194" stroke-width="0.03"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">车一乘　驾二马</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">席是新的　铺在车上</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一辆中尉之车</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">车行不改道　道向东</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　市鼓</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M574 214 L574 246 Q620 256 666 246 L666 214 Q620 204 574 214" stroke-width="0.3"/>
      <path d="M574 214 Q620 204 666 214" stroke-width="0.16"/>
      <path d="M574 246 Q620 256 666 246" stroke-width="0.16"/>
      <path d="M580 218 Q620 210 660 218" stroke-width="0.05"/>
      <path d="M580 242 Q620 250 660 242" stroke-width="0.05"/>
      <path d="M578 222 L578 240 M660 222 L660 240" stroke-width="0.06"/>
      <path d="M590 214 L590 200 M650 214 L650 200" stroke-width="0.14"/>
      <path d="M566 200 L674 200 L674 206 L566 206 Z" stroke-width="0.24"/>
      <path d="M580 206 L580 268 M660 206 L660 268" stroke-width="0.2"/>
      <path d="M572 264 L588 264 M652 264 L668 264" stroke-width="0.12"/>
      <path d="M566 200 L560 200 M674 200 L680 200" stroke-width="0.04"/>
      <path d="M600 250 L604 244 M640 249 L636 243" stroke-width="0.04"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">市有门　门有鼓</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">鼓不鸣　车过</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一只东市的市鼓</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">日出开市　日入闭市　以鼓不以钟</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十四回　名物三事：一件朝衣的冠带、一辆中尉之车、一只东市的市鼓
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　衣</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M96 272 L96 198 M96 264 L112 264" stroke-width="0.2"/>
      <path d="M98 200 L186 200" stroke-width="0.24"/>
      <path d="M186 200 Q190 204 186 208" stroke-width="0.12"/>
      <path d="M108 204 L100 244 L108 248 L118 212" stroke-width="0.26"/>
      <path d="M176 204 L184 244 L176 248 L166 212" stroke-width="0.26"/>
      <path d="M118 210 L112 264" stroke-width="0.26"/>
      <path d="M166 210 L172 264" stroke-width="0.26"/>
      <path d="M112 264 L172 264" stroke-width="0.3"/>
      <path d="M136 206 L141 218 L146 206" stroke-width="0.14"/>
      <path d="M120 240 L124 240 M160 240 L164 240" stroke-width="0.05"/>
      <path d="M112 250 Q141 246 172 250" stroke-width="0.06"/>
      <path d="M104 244 L102 248 M180 244 L182 248" stroke-width="0.03"/>
      <path d="M140 264 L140 268" stroke-width="0.04"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">衣不去　衣是衣　人是人</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">礼在衣上　刑亦在礼中</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一件挂起的朝衣</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">衣朝衣　斩东市　六字</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　盤刀</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M316 244 L444 244 L438 260 L322 260 Z" stroke-width="0.3"/>
      <path d="M324 250 L436 250" stroke-width="0.06"/>
      <path d="M330 256 L432 256" stroke-width="0.03"/>
      <path d="M330 238 L410 232 L414 236 L332 242 Z" stroke-width="0.26"/>
      <path d="M410 232 L422 235 L414 236" stroke-width="0.2"/>
      <path d="M330 238 L330 228 L340 228 L340 236" stroke-width="0.22"/>
      <path d="M334 231 L336 240 M338 230 L338 240" stroke-width="0.04"/>
      <path d="M350 236 L404 232" stroke-width="0.03"/>
      <path d="M370 235 L372 240" stroke-width="0.02"/>
      <path d="M324 244 L320 242 M438 244 L442 242" stroke-width="0.05"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">刀不新　新刀不利</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">利者一刀　钝者数刀</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一盘旧刀</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">案上有席　席上有刀　刀在盘中</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　轍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M528 272 L528 240 L712 240 L712 272" stroke-width="0.06"/>
      <path d="M528 240 L712 240" stroke-width="0.06"/>
      <path d="M536 258 Q580 252 624 258 Q668 264 706 258" stroke-width="0.26"/>
      <path d="M536 268 Q580 262 624 268 Q668 274 706 268" stroke-width="0.26"/>
      <path d="M536 254 Q580 248 624 254 Q668 260 706 254" stroke-width="0.06"/>
      <path d="M536 272 Q580 266 624 272 Q668 278 706 272" stroke-width="0.06"/>
      <path d="M560 246 L564 240 M576 244 L580 238 M594 246 L598 240 M610 244 L614 238 M628 248 L632 242 M646 246 L650 240 M664 248 L668 242 M682 246 L686 240 M700 250 L704 244" stroke-width="0.05"/>
      <path d="M548 266 L546 272 M604 274 L602 268 M668 276 L666 270" stroke-width="0.03"/>
      <path d="M528 240 L520 240 M712 240 L720 240" stroke-width="0.04"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">辙深二寸　是旧辙</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">地仍空　辙仍旧</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一段旧辙的土</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">东市之西　空地无人</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十四回　义理三事：一件挂起的朝衣、一盘旧刀、一段旧辙的土
</div>
</div>
"""


def a():
    return page("冠车鼓", "卷二 東市　第十四回　冠帶　車　市鼓", A_HTML, height=600, tip="三格：冠带·车·市鼓")


def b():
    return page("衣刀辙", "卷二 東市　第十四回　衣　盤刀　轍", B_HTML, height=600, tip="三格：空衣·旧刀·旧辙")


FIGS = {"lu014-a-sanwu": a, "lu014-b-sanshi": b}
