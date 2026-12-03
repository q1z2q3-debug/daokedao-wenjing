# -*- coding: utf-8 -*-
"""WJ005《第五回 露台 百金》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　尺</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 268 L238 268" stroke-width="0.12"/>
      <path d="M66 246 L214 226 L218 240 L70 260 Z" stroke-width="0.3"/>
      <path d="M66 250 L214 230" stroke-width="0.06"/>
      <path d="M84 243 L84 249 M104 240 L104 246 M124 237 L124 243 M144 234 L144 240 M164 231 L164 237 M184 228 L184 234" stroke-width="0.1"/>
      <path d="M94 241 L94 254 M114 238 L114 251 M134 235 L134 248 M154 232 L154 245 M174 229 L174 242" stroke-width="0.04"/>
      <path d="M196 228 L196 244" stroke-width="0.08"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">尺是竹的　一年換一把</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">竹縮一分　量出的地就多一分</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">匠的竹尺</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">交回時擦了一遍　土擦掉了</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　木</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M306 258 L374 258 L374 240 L306 240 Z" stroke-width="0.24"/>
      <path d="M306 258 Q300 249 306 240" stroke-width="0.2"/>
      <path d="M306 246 Q303 249 306 252" stroke-width="0.06"/>
      <path d="M374 258 Q380 249 374 240" stroke-width="0.16"/>
      <path d="M318 240 L318 258 M334 240 L334 258 M350 240 L350 258 M364 240 L364 258" stroke-width="0.03"/>
      <path d="M318 222 L386 222 L386 236 L318 236 Z" stroke-width="0.22"/>
      <path d="M318 222 Q312 229 318 236" stroke-width="0.18"/>
      <path d="M318 226 Q315 229 318 232" stroke-width="0.06"/>
      <path d="M386 222 Q392 229 386 236" stroke-width="0.14"/>
      <path d="M330 222 L330 236 M346 222 L346 236 M362 222 L362 236" stroke-width="0.03"/>
      <path d="M400 268 L404 254 L426 250 L440 258 L438 268 Z" stroke-width="0.26"/>
      <path d="M404 254 L418 262 L438 258" stroke-width="0.06"/>
      <path d="M446 268 L450 246 L470 248 L472 268 Z" stroke-width="0.24"/>
      <path d="M450 246 L458 252 L470 248" stroke-width="0.05"/>
      <path d="M410 262 L418 258 M452 258 L462 260" stroke-width="0.03"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">松沒有砍　石沒有運</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">留在原處的東西　會舊</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">原处未动的木石</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">木朽了做柴　石還用在門檻</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　衣</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 276 L724 276" stroke-width="0.12"/>
      <path d="M568 190 L600 184 L632 190 L640 234 L636 258 L588 258 L576 234 Z" stroke-width="0.3"/>
      <path d="M600 186 L600 258" stroke-width="0.05"/>
      <path d="M568 196 L600 190 L632 196" stroke-width="0.12"/>
      <path d="M576 234 L588 236 M636 234 L624 236" stroke-width="0.06"/>
      <path d="M554 196 L568 190 M646 196 L632 190" stroke-width="0.14"/>
      <path d="M576 240 L586 258 M624 240 L614 258" stroke-width="0.04"/>
      <path d="M588 258 Q600 262 612 258" stroke-width="0.14"/>
      <path d="M588 264 L612 264" stroke-width="0.1"/>
      <path d="M556 264 L660 264" stroke-width="0.06"/>
      <path d="M562 264 L562 274 M650 264 L650 274" stroke-width="0.04"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">下擺離地三寸</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">三寸是走的距離　也是省的水</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一件不曳地的衣</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">綈是厚帛　不練　所以不亮</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第五回　名物三事：匠的竹尺、原处未动的木石、一件不曳地的衣
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　線</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 260 L238 260" stroke-width="0.1"/>
      <path d="M82 232 L200 228 L210 256 L70 260 Z" stroke-width="0.18"/>
      <path d="M82 232 L200 228 M70 260 L210 256 M82 232 L70 260 M200 228 L210 256" stroke-width="0.1"/>
      <path d="M82 232 L82 222 L88 222 L88 232" stroke-width="0.16"/>
      <path d="M200 228 L200 218 L206 218 L206 228" stroke-width="0.16"/>
      <path d="M70 260 L70 250 L76 250 L76 260" stroke-width="0.14"/>
      <path d="M210 256 L210 246 L216 246 L216 256" stroke-width="0.14"/>
      <path d="M104 234 L98 258 M126 233 L120 257 M148 231 L142 256 M170 230 L164 254 M188 229 L182 253" stroke-width="0.03"/>
      <path d="M56 256 L60 248 M78 257 L82 249 M198 252 L202 244 M224 250 L228 242" stroke-width="0.03"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">繩弹的白灰線　雨一來就散</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">線散了　地上還有淺痕</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">地上未起的一条台基线</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">四角四根木橛　橛是棗木的</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　斗</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 270 L484 270" stroke-width="0.1"/>
      <path d="M288 240 L302 240 L299 262 L291 262 Z" stroke-width="0.12"/>
      <path d="M306 240 L320 240 L317 262 L309 262 Z" stroke-width="0.12"/>
      <path d="M324 240 L338 240 L335 262 L327 262 Z" stroke-width="0.12"/>
      <path d="M342 240 L356 240 L353 262 L345 262 Z" stroke-width="0.12"/>
      <path d="M360 240 L374 240 L371 262 L363 262 Z" stroke-width="0.12"/>
      <path d="M378 240 L392 240 L389 262 L381 262 Z" stroke-width="0.12"/>
      <path d="M396 240 L410 240 L407 262 L399 262 Z" stroke-width="0.12"/>
      <path d="M414 240 L428 240 L425 262 L417 262 Z" stroke-width="0.12"/>
      <path d="M432 240 L446 240 L443 262 L435 262 Z" stroke-width="0.12"/>
      <path d="M450 240 L464 240 L461 262 L453 262 Z" stroke-width="0.12"/>
      <path d="M288 232 Q302 228 316 232 M324 232 Q338 228 352 232 M360 232 Q374 228 388 232 M396 232 Q410 228 424 232 M432 232 Q446 228 460 232" stroke-width="0.04"/>
      <path d="M294 246 L296 256 M330 246 L332 256 M366 246 L368 256 M402 246 L404 256 M438 246 L440 256" stroke-width="0.03"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">十隻斗　十家的產</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一家的斗　一年量一回落</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">十只并排的斗</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">並在一處　就是一座台</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　瓦</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 270 L724 270" stroke-width="0.12"/>
      <path d="M584 202 Q588 198 592 202 L594 214 Q632 220 634 240 Q634 264 610 266 L586 266 Q562 264 564 240 Q566 220 584 214 Z" stroke-width="0.3"/>
      <path d="M594 214 Q612 216 618 226" stroke-width="0.06"/>
      <path d="M570 232 Q566 246 572 258" stroke-width="0.06"/>
      <path d="M584 202 L592 202 L594 210 L586 210 Z" stroke-width="0.16"/>
      <path d="M566 244 Q600 250 632 244" stroke-width="0.05"/>
      <path d="M572 254 Q600 259 628 253" stroke-width="0.04"/>
      <path d="M556 266 L676 266" stroke-width="0.1"/>
      <path d="M560 266 L560 274 M672 266 L672 274" stroke-width="0.04"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">瓦器不上釉　粗</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">粗的瓦　比金的便宜</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一只瓦罐</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">霸陵之器皆瓦　不用金銀銅錫</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第五回　義理三事：未起的台基线、十只并排的斗、一只瓦罐
</div>
</div>
"""


def a():
    return page("尺木衣", "卷一 露台　第五回　尺　木　衣", A_HTML, height=600, tip="三格：竹尺·木石·不曳地的衣")


def b():
    return page("线斗瓦", "卷一 露台　第五回　線　斗　瓦", B_HTML, height=600, tip="三格：台基线·十斗·瓦罐")


FIGS = {"lu005-a-sanwu": a, "lu005-b-sanshi": b}
