# -*- coding: utf-8 -*-
"""WJ011《第十一回 博局 吳太子》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　局</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M86 264 L100 192 L186 192 L200 264 Z" stroke-width="0.34"/>
      <path d="M92 258 L104 198 L182 198 L194 258 Z" stroke-width="0.1"/>
      <path d="M86 264 L86 270 L200 270 L200 264" stroke-width="0.18"/>
      <path d="M129 192 L124 264 M157 192 L162 264" stroke-width="0.26"/>
      <path d="M97 210 L190 210 M93 228 L193 228 M90 246 L196 246" stroke-width="0.26"/>
      <path d="M99 205 L99 215 M187 205 L187 215 M95 223 L95 233 M191 223 L191 233 M92 241 L92 251 M194 241 L194 251" stroke-width="0.05"/>
      <circle cx="140" cy="237" r="4.4" stroke-width="0.2"/>
      <path d="M140 233 L140 241" stroke-width="0.04"/>
      <path d="M88 264 L104 264 M182 264 L198 264" stroke-width="0.1"/>
      <path d="M100 196 L100 188 L108 188" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">十二道　中一道曰水</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">板一尺五寸　厚四分</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一张博局</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">枣木　漆落一片　见木</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　箸</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M302 262 L374 230 M302 266 L374 234" stroke-width="0.22"/>
      <path d="M312 250 L384 218 M312 254 L384 222" stroke-width="0.22"/>
      <path d="M322 238 L394 206 M322 242 L394 210" stroke-width="0.22"/>
      <path d="M332 268 L404 236 M332 272 L404 240" stroke-width="0.22"/>
      <path d="M342 254 L414 222 M342 258 L414 226" stroke-width="0.22"/>
      <path d="M352 242 L424 210 M352 246 L424 214" stroke-width="0.22"/>
      <path d="M374 230 L380 234 M384 218 L390 222 M394 206 L400 210 M404 236 L410 240 M414 222 L420 226 M424 210 L430 214" stroke-width="0.16"/>
      <path d="M300 258 L306 262 M310 246 L316 250 M320 234 L326 238" stroke-width="0.14"/>
      <path d="M344 258 L348 264 M364 248 L368 254" stroke-width="0.04"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">六枚同投　看几仰几覆</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">落出局外者　此投不算</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">六枚竹箸</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">长六寸　一头平一头斜</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　棋</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <circle cx="560" cy="224" r="7.2" stroke-width="0.3"/>
      <circle cx="581" cy="222" r="7.2" stroke-width="0.3"/>
      <circle cx="602" cy="223" r="7.2" stroke-width="0.3"/>
      <circle cx="623" cy="222" r="7.2" stroke-width="0.3"/>
      <circle cx="644" cy="224" r="7.2" stroke-width="0.3"/>
      <circle cx="665" cy="223" r="7.2" stroke-width="0.3"/>
      <circle cx="570" cy="250" r="7.2" fill="#1B1A17" stroke-width="0.3"/>
      <circle cx="591" cy="249" r="7.2" fill="#1B1A17" stroke-width="0.3"/>
      <circle cx="612" cy="250" r="7.2" fill="#1B1A17" stroke-width="0.3"/>
      <circle cx="633" cy="249" r="7.2" fill="#1B1A17" stroke-width="0.3"/>
      <circle cx="654" cy="250" r="7.2" fill="#1B1A17" stroke-width="0.3"/>
      <circle cx="675" cy="249" r="7.2" fill="#1B1A17" stroke-width="0.3"/>
      <path d="M556 230 Q560 232 564 230 M577 228 Q581 230 585 228 M598 229 Q602 231 606 229 M619 228 Q623 230 627 228 M640 230 Q644 232 648 230 M661 229 Q665 231 669 229" stroke-width="0.05"/>
      <path d="M567 256 Q571 258 575 256 M588 255 Q592 257 596 255 M609 256 Q613 258 617 256 M630 255 Q634 257 638 255 M651 256 Q655 258 659 256 M672 255 Q676 257 680 255" stroke-width="0.09"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">十二枚　白六黑六</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">先白者　礼也　非让也</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">十二枚棋子</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">小而易滚　滚到案下　要找</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十回　名物三事：一张博局、六枚竹箸、十二枚棋子
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　几</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M92 218 L190 218 L190 226 L92 226 Z" stroke-width="0.3"/>
      <path d="M100 226 L100 260 M182 226 L182 260" stroke-width="0.28"/>
      <path d="M108 222 L108 254 M174 222 L174 254" stroke-width="0.1"/>
      <path d="M92 260 L112 260 L112 264 L92 264 Z" stroke-width="0.22"/>
      <path d="M170 260 L190 260 L190 264 L170 264 Z" stroke-width="0.22"/>
      <path d="M104 260 L104 264 M178 260 L178 264" stroke-width="0.06"/>
      <path d="M96 221 L96 223 M186 221 L186 223" stroke-width="0.04"/>
      <path d="M120 218 L120 226 M152 218 L152 226" stroke-width="0.05"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">赐老者　坐时所凭</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">面平无饰　足下有跗</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一只木几</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">高三尺　几在座右</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　杖</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M368 266 L376 266 M378 196 L398 196" stroke-width="0.1"/>
      <path d="M376 262 Q370 226 376 194 M384 262 Q378 226 384 194" stroke-width="0.28"/>
      <path d="M376 194 Q376 182 390 182 Q404 182 404 194 Q404 206 390 206 Q376 206 376 194" stroke-width="0.26"/>
      <path d="M380 190 Q382 185 390 185 Q397 185 398 190" stroke-width="0.08"/>
      <path d="M400 196 Q412 200 410 210" stroke-width="0.1"/>
      <path d="M381 258 Q390 262 384 266" stroke-width="0.05"/>
      <path d="M378 226 L382 226 M377 240 L382 240 M378 252 L382 252" stroke-width="0.04"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">长齐腰　头琢作鸠形</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">受杖不拜　礼为老减</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一根鸠头杖</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">行时所扶　杖在几侧</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　简</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M590 190 L646 190 L646 266 L590 266 Z" stroke-width="0.3"/>
      <path d="M596 196 L640 196 M596 260 L640 260" stroke-width="0.06"/>
      <path d="M590 208 L646 208 M590 248 L646 248" stroke-width="0.1"/>
      <path d="M586 268 L650 268" stroke-width="0.12"/>
      <path d="M592 190 L592 186 M644 190 L644 186" stroke-width="0.04"/>
    </g>
    <text x="618" y="238" text-anchor="middle" font-size="26" fill="#1B1A17" stroke="none" font-family="serif">削</text>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一简一事　书过则削</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">削者刮去　刮过再书</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一枚写削的竹简</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">新简先磨　磨过才着墨</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十回　义理三事：一只木几、一根鸠头杖、一枚写削的竹简
</div>
</div>
"""


def a():
    return page("局箸棋", "卷二 東市　第十一回　局　箸　棋", A_HTML, height=600, tip="三格：博局·竹箸·棋子")


def b():
    return page("几杖简", "卷二 東市　第十一回　几　杖　简", B_HTML, height=600, tip="三格：木几·鸠头杖·竹简")


FIGS = {"lu011-a-sanwu": a, "lu011-b-sanshi": b}
