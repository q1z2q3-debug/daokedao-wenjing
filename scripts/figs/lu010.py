# -*- coding: utf-8 -*-
"""WJ010《第十回 遺詔 霸陵》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　瓦罐</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M116 198 L166 198 L168 208 L114 208 Z" stroke-width="0.28"/>
      <path d="M118 208 Q106 224 108 244 Q112 264 141 266 Q170 264 174 244 Q176 224 164 208" stroke-width="0.3"/>
      <path d="M120 214 Q118 240 124 258" stroke-width="0.08"/>
      <path d="M162 214 Q164 240 158 258" stroke-width="0.08"/>
      <path d="M112 224 Q94 226 92 238 Q94 250 110 250" stroke-width="0.18"/>
      <path d="M170 224 Q188 226 190 238 Q188 250 172 250" stroke-width="0.18"/>
      <path d="M110 232 Q104 236 106 242 M172 232 Q178 236 176 242" stroke-width="0.05"/>
      <path d="M116 252 Q141 258 166 252" stroke-width="0.04"/>
      <path d="M114 240 Q141 246 168 240" stroke-width="0.04"/>
      <path d="M116 198 L116 194 M166 198 L166 194" stroke-width="0.06"/>
      <path d="M120 264 L162 264" stroke-width="0.1"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">陶不貴　貴的是柴</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">日常之物　入了棺還是日常</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一只瓦罐</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">不以金銀銅錫為飾</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　絰</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M312 246 Q312 214 350 206 Q392 198 426 214 Q448 226 444 244 Q438 262 408 266 Q366 274 334 262 Q314 256 312 246" stroke-width="0.3"/>
      <path d="M324 246 Q324 220 354 214 Q392 206 420 218 Q438 228 434 242 Q428 256 404 260 Q368 268 342 258 Q326 252 324 246" stroke-width="0.24"/>
      <path d="M330 224 L336 230 M348 214 L354 220 M374 206 L380 212 M400 208 L406 214 M420 216 L426 222 M430 238 L436 244 M420 256 L426 250 M392 264 L398 258 M366 268 L372 262 M344 260 L350 254" stroke-width="0.04"/>
      <path d="M436 232 Q448 238 446 250" stroke-width="0.14"/>
      <path d="M440 244 Q440 252 434 256" stroke-width="0.1"/>
      <path d="M314 240 L306 236 M334 262 L330 268" stroke-width="0.05"/>
      <path d="M356 244 L356 252 M386 238 L386 246 M414 238 L414 246" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">麻帶一條　寬不過三寸</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">寬了費麻　也費工</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一条三寸麻绖</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">三日之後　就脫了它</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　無字石</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M584 262 L578 214 Q580 196 600 190 Q626 184 646 194 Q664 202 662 222 L664 262" stroke-width="0.3"/>
      <path d="M584 262 L664 262" stroke-width="0.16"/>
      <path d="M596 196 Q604 208 600 224 Q596 240 604 252" stroke-width="0.06"/>
      <path d="M646 198 Q638 212 644 228 Q650 244 640 256" stroke-width="0.06"/>
      <path d="M580 240 Q600 236 620 238 Q644 240 662 236" stroke-width="0.04"/>
      <path d="M592 262 Q596 268 604 266 M648 262 Q652 268 660 266" stroke-width="0.08"/>
      <path d="M566 264 Q568 256 576 256 M672 264 Q670 256 662 256" stroke-width="0.05"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">不立碑　碑上無字</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">無字　後人就少一分好奇</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一块无字的石</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">石上沒有字　也就沒有路引</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十回　名物三事：一只瓦罐、一条三寸麻绖、一块无字的石
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　北山石</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M76 262 L70 206 Q72 190 90 186 L166 178 Q194 180 200 200 L204 262" stroke-width="0.3"/>
      <path d="M76 262 L204 262" stroke-width="0.18"/>
      <path d="M96 188 L100 210 L94 236 L100 258" stroke-width="0.06"/>
      <path d="M140 184 L136 210 L142 238 L136 258" stroke-width="0.06"/>
      <path d="M176 182 L180 208 L174 236 L180 256" stroke-width="0.05"/>
      <path d="M78 216 Q110 222 140 218 Q176 214 200 220" stroke-width="0.04"/>
      <path d="M88 196 L96 194 M112 192 L120 190 M156 188 L164 186" stroke-width="0.05"/>
      <path d="M62 264 Q64 256 72 256 M212 264 Q210 256 202 256" stroke-width="0.05"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一塊千斤　百人抬</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">抬得動石　抬不動話</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">北山的一块石</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">石椁之議　這裡打住</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　璧</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <ellipse cx="380" cy="230" rx="58" ry="34" stroke-width="0.3"/>
      <ellipse cx="380" cy="230" rx="20" ry="12" stroke-width="0.24"/>
      <ellipse cx="380" cy="230" rx="46" ry="26" stroke-width="0.1"/>
      <path d="M336 216 Q342 210 348 216 Q342 222 336 216" stroke-width="0.06"/>
      <path d="M360 206 Q366 200 372 206 Q366 212 360 206" stroke-width="0.06"/>
      <path d="M392 206 Q398 200 404 206 Q398 212 392 206" stroke-width="0.06"/>
      <path d="M416 216 Q422 210 428 216 Q422 222 416 216" stroke-width="0.06"/>
      <path d="M340 246 Q346 240 352 246 Q346 252 340 246" stroke-width="0.06"/>
      <path d="M368 254 Q374 248 380 254 Q374 260 368 254" stroke-width="0.06"/>
      <path d="M398 252 Q404 246 410 252 Q404 258 398 252" stroke-width="0.06"/>
      <path d="M340 226 Q346 220 352 226 Q346 232 340 226" stroke-width="0.04"/>
      <path d="M414 240 Q420 234 426 240 Q420 246 414 240" stroke-width="0.04"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">可欲之物　一枚璧就夠</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">有它　南山也有縫</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一只玉璧</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">無可欲　則無戚</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　平土</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 274 L724 274" stroke-width="0.16"/>
      <path d="M524 250 Q560 244 596 248 Q634 252 668 246 Q696 242 716 244" stroke-width="0.22"/>
      <path d="M524 256 Q560 250 596 254 Q634 258 668 252 Q696 248 716 250" stroke-width="0.12"/>
      <path d="M524 262 Q560 258 596 262 Q634 266 668 260 Q696 256 716 258" stroke-width="0.1"/>
      <path d="M540 250 L544 244 M556 248 L560 242 M576 246 L580 240 M600 248 L604 242 M624 250 L628 244 M648 248 L652 242 M672 246 L676 240 M696 244 L700 238" stroke-width="0.05"/>
      <path d="M536 256 Q540 252 546 254 M568 256 Q572 252 578 254 M604 258 Q608 254 614 256 M636 258 Q640 254 646 256 M668 254 Q672 250 678 252 M700 252 Q704 248 710 250" stroke-width="0.04"/>
      <path d="M552 268 L556 262 M572 270 L576 264 M596 268 L600 262 M620 270 L624 264 M644 268 L648 262 M668 270 L672 264 M692 266 L696 260" stroke-width="0.04"/>
      <path d="M524 232 L524 250 M716 232 L716 244" stroke-width="0.05"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">不封不樹　與四野同高</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">看不出　才算辦成了</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">霸陵的一道平土</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">不起墳　草長得比別處青</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十回　義理三事：北山的一块石、一只玉璧、霸陵的一道平土
</div>
</div>
"""


def a():
    return page("瓦绖石", "卷一 露臺　第十回　瓦罐　絰　石", A_HTML, height=600, tip="三格：瓦罐·麻绖·无字石")


def b():
    return page("石璧平土", "卷一 露臺　第十回　北山　璧　平土", B_HTML, height=600, tip="三格：北山石·玉璧·平土")


FIGS = {"lu010-a-sanwu": a, "lu010-b-sanshi": b}
