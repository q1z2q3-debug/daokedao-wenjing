# -*- coding: utf-8 -*-
"""WJ006《第六回 缇萦 上书》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　牍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M96 196 L96 268 L132 268 L132 196 Z" stroke-width="0.3"/>
      <path d="M140 194 L140 266 L176 266 L176 194 Z" stroke-width="0.3"/>
      <path d="M132 214 L140 214 M132 232 L140 232 M132 250 L140 250" stroke-width="0.14"/>
      <path d="M132 214 Q136 218 140 214" stroke-width="0.08"/>
      <path d="M102 206 L126 206 M102 218 L126 218 M102 230 L126 230 M102 242 L126 242 M102 254 L120 254" stroke-width="0.05"/>
      <path d="M146 204 L170 204 M146 216 L170 216 M146 228 L170 228 M146 240 L166 240" stroke-width="0.05"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">兩片牍　一條繩連著</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">二百字　剛好寫滿</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">两片相连的牍</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一兩片之間　一道繩</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　泥</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 274 L484 274" stroke-width="0.12"/>
      <path d="M352 242 Q344 228 360 220 Q378 213 396 215 Q416 218 426 230 Q432 246 422 257 Q402 265 378 263 Q358 262 352 250" stroke-width="0.28"/>
      <path d="M338 240 L352 241 M336 244 L352 245" stroke-width="0.12"/>
      <path d="M426 234 L442 226 M424 238 L440 230" stroke-width="0.12"/>
      <ellipse cx="390" cy="244" rx="17" ry="8.5" stroke-width="0.18"/>
      <path d="M378 241 Q390 236 402 241 M377 245 Q390 240 403 245 M378 250 Q390 245 402 250" stroke-width="0.06"/>
      <path d="M386 246 Q390 241 394 246" stroke-width="0.04"/>
      <path d="M360 226 L364 232 M414 224 L410 230" stroke-width="0.04"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">泥上按一個指　沒有印</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">指紋清楚　看的人才知是本人</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">封泥上的一枚指印</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">用力按　才按得出紋</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　繩</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M596 272 Q548 268 552 252 Q558 236 596 232 Q634 236 640 252 Q636 268 596 272" stroke-width="0.26"/>
      <path d="M598 264 Q564 261 566 251 Q570 241 598 238 Q626 241 630 251 Q626 261 598 264" stroke-width="0.18"/>
      <path d="M600 254 Q578 252 580 248 Q584 244 600 243 Q616 244 618 248 Q614 252 600 254" stroke-width="0.12"/>
      <path d="M640 252 Q654 246 662 238" stroke-width="0.2"/>
      <path d="M656 238 Q662 232 668 236 Q672 242 666 246 Q660 248 656 244" stroke-width="0.16"/>
      <path d="M666 246 Q672 250 668 256" stroke-width="0.12"/>
      <path d="M552 252 L556 264 M640 252 L636 264" stroke-width="0.04"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一條繩　先捆行李</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">後來還有別的用處</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一条捆行李的绳</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">盤成一把　打了結</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第六回　名物三事：两片相连的牍、封泥上的一枚指印、一条捆行李的绳
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　阙</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 268 L238 268" stroke-width="0.12"/>
      <path d="M82 268 L82 186 L106 186 L106 268" stroke-width="0.28"/>
      <path d="M80 186 L108 186 L108 178 L80 178 Z" stroke-width="0.22"/>
      <path d="M176 268 L176 186 L200 186 L200 268" stroke-width="0.28"/>
      <path d="M174 186 L202 186 L202 178 L174 178 Z" stroke-width="0.22"/>
      <path d="M108 182 L174 182" stroke-width="0.26"/>
      <path d="M112 170 L170 170 M112 176 L170 176" stroke-width="0.14"/>
      <path d="M118 170 L118 182 M136 170 L136 182 M152 170 L152 182" stroke-width="0.05"/>
      <path d="M76 268 L112 268 M170 268 L206 268" stroke-width="0.16"/>
      <path d="M62 270 L66 260 M56 270 L60 260 M212 270 L216 260 M220 270 L224 260" stroke-width="0.04"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">闕是兩座高台　上有橫楣</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">站在闕下　一日四個時辰</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">阙下的柱与横楣</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">石礎被腳磨得發亮</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　简</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 270 L484 270" stroke-width="0.12"/>
      <path d="M330 198 L330 262 L352 262 L352 198 Z" stroke-width="0.26"/>
      <path d="M366 196 L366 260 L388 260 L388 196 Z" stroke-width="0.26"/>
      <path d="M402 198 L402 262 L424 262 L424 198 Z" stroke-width="0.26"/>
      <path d="M336 210 L346 210 M336 224 L346 224 M336 238 L342 238" stroke-width="0.06"/>
      <path d="M372 208 L382 208 M372 222 L382 222 M372 236 L378 236" stroke-width="0.06"/>
      <path d="M408 210 L418 210 M408 224 L418 224 M408 238 L414 238" stroke-width="0.06"/>
      <path d="M340 250 L340 256 M376 248 L376 254 M412 250 L412 256" stroke-width="0.1"/>
      <path d="M322 268 L432 268" stroke-width="0.08"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">三片簡　三條刑　三條換法</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一條一行　寫在令上</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">三片并排的简</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">黥　劓　刖　各有一條替的</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　囊</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M594 178 L650 178" stroke-width="0.3"/>
      <path d="M598 178 L598 172 M646 178 L646 172" stroke-width="0.12"/>
      <path d="M606 178 Q610 190 616 196" stroke-width="0.2"/>
      <path d="M638 178 Q632 190 626 196" stroke-width="0.2"/>
      <path d="M614 196 Q592 208 588 230 Q586 250 600 260 Q622 268 640 258 Q652 246 650 228 Q646 206 626 196" stroke-width="0.32"/>
      <path d="M612 198 Q620 204 628 198" stroke-width="0.1"/>
      <path d="M590 220 Q620 226 648 220" stroke-width="0.06"/>
      <path d="M588 240 Q620 246 650 240" stroke-width="0.05"/>
      <path d="M596 254 Q620 262 642 252" stroke-width="0.04"/>
      <path d="M604 206 L608 214 M634 206 L630 214" stroke-width="0.05"/>
      <path d="M614 196 Q620 200 626 196" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">囊掛在牆上　三味常藥</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">乾姜　桂　甘草</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">墙上的一只药囊</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">醫的名　比倉令的名大</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第六回　義理三事：阙下的柱与横楣、三片并排的简、墙上的一只药囊
</div>
</div>
"""


def a():
    return page("牍泥绳", "卷一 露台　第六回　牍　泥　繩", A_HTML, height=600, tip="三格：两片牍·封泥指印·一条绳")


def b():
    return page("阙简囊", "卷一 露台　第六回　闕　簡　囊", B_HTML, height=600, tip="三格：阙柱·三片简·药囊")


FIGS = {"lu006-a-sanwu": a, "lu006-b-sanshi": b}
