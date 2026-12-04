# -*- coding: utf-8 -*-
"""WJ019《第十九回 梁》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　酒卮</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M118 214 L118 258 Q118 264 124 264 L158 264 Q164 264 164 258 L164 214" stroke-width="0.3"/>
      <path d="M118 214 Q141 205 164 214 Q141 223 118 214" stroke-width="0.26"/>
      <path d="M124 216 Q141 208 158 216" stroke-width="0.06"/>
      <path d="M118 226 Q141 216 164 226" stroke-width="0.05"/>
      <path d="M122 258 L122 270 M138 264 L138 272 M158 258 L158 270" stroke-width="0.22"/>
      <path d="M164 226 Q176 232 164 242" stroke-width="0.2"/>
      <path d="M118 236 L112 236" stroke-width="0.08"/>
      <path d="M126 240 L156 240 M126 248 L156 248" stroke-width="0.04"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">酒半而言　言在其後</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">杯中之物　不入於簡</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一只酒卮</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">太后置酒　帝與王燕飲</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　東苑</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M296 272 L296 230 L462 230 L462 272" stroke-width="0.06"/>
      <path d="M292 236 L466 236" stroke-width="0.24"/>
      <path d="M292 262 L466 262" stroke-width="0.16"/>
      <path d="M300 236 L300 272 M314 236 L314 272 M328 236 L328 272 M342 236 L342 272 M356 236 L356 272 M370 236 L370 272 M384 236 L384 272 M398 236 L398 272 M412 236 L412 272 M426 236 L426 272 M440 236 L440 272 M454 236 L454 272" stroke-width="0.18"/>
      <path d="M296 230 L302 220 L310 230 M330 230 L336 218 L342 230 M366 230 L372 216 L378 230 M400 230 L406 218 L412 230 M436 230 L442 220 L448 230" stroke-width="0.12"/>
      <path d="M410 272 L410 244 L424 244 L424 272" stroke-width="0.2"/>
      <path d="M406 244 L406 232 L428 232 L428 244" stroke-width="0.22"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">方三百餘里　屬之梁</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">苑在　則形在　形在則議起</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一段东苑</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">築苑三百里　擬於天子</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　斧質</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M556 248 L690 248 L690 272 L556 272 Z" stroke-width="0.3"/>
      <path d="M566 252 L682 252 M562 262 L686 262" stroke-width="0.04"/>
      <path d="M566 272 L566 278 M682 272 L682 278" stroke-width="0.1"/>
      <path d="M636 248 L636 194" stroke-width="0.2"/>
      <path d="M636 200 L600 204 L600 234 L636 238 Z" stroke-width="0.26"/>
      <path d="M600 204 Q592 218 600 234" stroke-width="0.18"/>
      <path d="M620 202 L620 237" stroke-width="0.06"/>
      <path d="M632 196 L640 196" stroke-width="0.12"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">砧在其下　刃在其上</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">伏者自置於其上　非人使之</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一具斧质</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">至闕下　伏斧質　謝罪</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十九回　名物三事：一只酒卮、一段东苑、一具斧质
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　半券</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M74 236 L132 236 L132 258 L74 258 Z" stroke-width="0.3"/>
      <path d="M132 244 L138 240 L138 254 L132 250" stroke-width="0.2"/>
      <path d="M74 244 L68 240 L68 254 L74 250" stroke-width="0.2"/>
      <path d="M86 240 L86 254 M96 240 L96 254 M106 240 L106 254 M116 240 L116 254" stroke-width="0.04"/>
      <path d="M86 244 L96 244 M106 248 L116 248" stroke-width="0.08"/>
      <path d="M146 262 L196 262 L196 270 L146 270 Z" stroke-width="0.26"/>
      <path d="M146 266 L138 264 M146 268 L140 272" stroke-width="0.16"/>
      <path d="M196 262 L204 258 L204 266 L196 270" stroke-width="0.16"/>
      <path d="M156 266 L166 266 L166 270 L156 270" stroke-width="0.06"/>
      <path d="M110 268 L142 268" stroke-width="0.04"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">券分為二　各執其一</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">合則信　不合則無信</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">半张之券</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一句之诺　只在二人之口</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　匕首</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M308 246 L362 236 L374 236 L374 254 L362 254 L308 248 Z" stroke-width="0.26"/>
      <path d="M308 246 L374 245" stroke-width="0.1"/>
      <path d="M374 234 L380 234 L380 256 L374 256 Z" stroke-width="0.2"/>
      <path d="M380 240 L416 240 L416 250 L380 250 Z" stroke-width="0.2"/>
      <path d="M388 240 L388 250 M396 240 L396 250 M404 240 L404 250" stroke-width="0.05"/>
      <circle cx="420" cy="245" r="3.4" stroke-width="0.14"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">刃入而不出　不由白日</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">十餘人者　非一日　非一處</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一柄匕首</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">陰使人刺袁盎　及議臣十餘人</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　五印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M540 242 L566 242 L566 264 L540 264 Z" stroke-width="0.26"/>
      <path d="M540 253 L566 253 M553 242 L553 264" stroke-width="0.08"/>
      <path d="M574 236 L600 236 L600 258 L574 258 Z" stroke-width="0.26"/>
      <path d="M574 247 L600 247 M587 236 L587 258" stroke-width="0.08"/>
      <path d="M608 242 L634 242 L634 264 L608 264 Z" stroke-width="0.26"/>
      <path d="M608 253 L634 253 M621 242 L621 264" stroke-width="0.08"/>
      <path d="M642 236 L668 236 L668 258 L642 258 Z" stroke-width="0.26"/>
      <path d="M642 247 L668 247 M655 236 L655 258" stroke-width="0.08"/>
      <path d="M676 242 L702 242 L702 264 L676 264 Z" stroke-width="0.26"/>
      <path d="M676 253 L702 253 M689 242 L689 264" stroke-width="0.08"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一國之地　五分</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">分者非裂其土　是裂其勢</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">五方之印</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">五男皆王　女五人食湯沐邑</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十九回　义理三事：半张之券、一柄匕首、五方之印
</div>
</div>
"""


def a():
    return page("卮苑質", "卷二 東市　第十九回　酒卮　東苑　斧質", A_HTML, height=600, tip="三格：酒卮·东苑·斧质")


def b():
    return page("券刃印", "卷二 東市　第十九回　半券　匕首　五印", B_HTML, height=600, tip="三格：半券·匕首·五印")


FIGS = {"lu019-a-sanwu": a, "lu019-b-sanshi": b}
