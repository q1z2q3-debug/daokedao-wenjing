# -*- coding: utf-8 -*-
"""WJ003《第三回 贾生 长沙》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　策</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M96 218 Q142 213 150 218 L150 262 Q142 267 96 262 Z" stroke-width="0.3"/>
      <path d="M96 218 Q86 240 96 262" stroke-width="0.26"/>
      <path d="M96 226 Q88 240 96 254" stroke-width="0.14"/>
      <path d="M96 236 Q92 240 96 246" stroke-width="0.1"/>
      <path d="M104 232 L146 230 M104 248 L146 246" stroke-width="0.16"/>
      <path d="M112 222 L112 258 M126 221 L126 257 M140 220 L140 256" stroke-width="0.05"/>
      <path d="M150 228 L192 226 L194 244 L150 246" stroke-width="0.16"/>
      <path d="M158 232 L160 240 M168 231 L170 239 M180 230 L182 238" stroke-width="0.05"/>
      <path d="M186 226 L186 244" stroke-width="0.04"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">卷著的策　上面的字誰也沒看</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">卷起是為了不被風翻頁</text>
    <text x="141" y="294" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一卷未展的策</text>
    <text x="141" y="314" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">不展　是因為展了就要有人答</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　纜</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 274 L484 274" stroke-width="0.12"/>
      <path d="M334 192 L334 272" stroke-width="0.28"/>
      <path d="M352 192 L352 272" stroke-width="0.28"/>
      <path d="M328 186 L358 186 L358 193 L328 193 Z" stroke-width="0.22"/>
      <path d="M334 204 L352 204 M334 208 L352 208" stroke-width="0.08"/>
      <path d="M324 262 Q348 250 372 262 Q348 274 324 262" stroke-width="0.2"/>
      <path d="M326 254 Q348 243 370 254 Q348 265 326 254" stroke-width="0.18"/>
      <path d="M328 246 Q348 236 368 246 Q348 256 328 246" stroke-width="0.16"/>
      <path d="M372 262 Q388 258 396 246 Q402 236 414 232" stroke-width="0.2"/>
      <path d="M372 254 Q384 250 392 240" stroke-width="0.1"/>
      <path d="M408 234 L420 230 L422 238 L410 242 Z" stroke-width="0.12"/>
      <path d="M330 268 L340 263 M344 270 L354 264 M358 268 L368 262" stroke-width="0.04"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">纜一圈一圈盤在樁上</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">盤得越緊　解的時候越慢</text>
    <text x="380" y="294" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">船头的缆</text>
    <text x="380" y="314" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">解纜的人　不必問往哪</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　席</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 274 L724 274" stroke-width="0.12"/>
      <path d="M548 238 L682 226 L694 264 L560 276 Z" stroke-width="0.3"/>
      <path d="M682 226 Q690 234 694 246" stroke-width="0.2"/>
      <path d="M694 264 Q700 258 696 250" stroke-width="0.14"/>
      <path d="M548 238 L560 276 M570 235 L582 273 M592 232 L604 270 M614 230 L626 268 M636 228 L648 266 M658 226 L670 264" stroke-width="0.05"/>
      <path d="M548 246 L686 234 M551 254 L689 242 M554 262 L692 250 M557 270 L694 258" stroke-width="0.05"/>
      <path d="M568 240 L574 274 M610 236 L616 270 M652 231 L658 265" stroke-width="0.03"/>
      <path d="M676 228 L680 220 L686 224" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">坐隅那塊席　鋪在屋角</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">席上有一個凹　凹是坐出來的</text>
    <text x="618" y="294" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">坐隅那块席</text>
    <text x="618" y="314" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">邊是捲的　去年曬過</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第三回　名物三事：一卷未展的策、船头的缆、坐隅那块席
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　水</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 190 L238 190" stroke-width="0.3"/>
      <path d="M44 176 L238 176" stroke-width="0.1"/>
      <path d="M52 190 L52 180 M64 190 L64 180 M76 190 L76 180 M88 190 L88 180 M100 190 L100 180 M112 190 L112 180 M124 190 L124 180 M136 190 L136 180 M148 190 L148 180 M160 190 L160 180 M172 190 L172 180 M184 190 L184 180 M196 190 L196 180 M208 190 L208 180 M220 190 L220 180 M232 190 L232 180" stroke-width="0.04"/>
      <path d="M44 202 Q72 196 100 202 Q128 208 156 202 Q184 196 212 202 Q226 205 238 202" stroke-width="0.18"/>
      <path d="M44 216 Q72 210 100 216 Q128 222 156 216 Q184 210 212 216 Q226 219 238 216" stroke-width="0.16"/>
      <path d="M44 230 Q72 224 100 230 Q128 236 156 230 Q184 224 212 230 Q226 233 238 230" stroke-width="0.14"/>
      <path d="M44 244 Q72 238 100 244 Q128 250 156 244 Q184 238 212 244 Q226 247 238 244" stroke-width="0.1"/>
      <path d="M44 258 Q72 252 100 258 Q128 264 156 258 Q184 252 212 258 Q226 261 238 258" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">岸在上　水在下</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">水不換　所以記得走過的人</text>
    <text x="141" y="294" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">湘水与岸</text>
    <text x="141" y="314" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">投書給水　不給岸</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　席</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 276 L484 276" stroke-width="0.12"/>
      <path d="M290 242 L372 235 L378 262 L296 270 Z" stroke-width="0.18"/>
      <path d="M290 242 L296 270 M318 240 L324 268 M346 237 L352 266" stroke-width="0.05"/>
      <path d="M310 244 L316 268 M338 241 L344 266" stroke-width="0.03"/>
      <path d="M382 250 L464 240 L470 268 L388 278 Z" stroke-width="0.3"/>
      <path d="M382 250 L388 278 M410 247 L416 275 M438 244 L444 272" stroke-width="0.05"/>
      <path d="M400 252 L406 276 M428 249 L434 273" stroke-width="0.03"/>
      <path d="M378 244 L458 234" stroke-width="0.08"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">前一張　後一張　差半尺</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">挪席不算挪國</text>
    <text x="380" y="294" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">前移的半席</text>
    <text x="380" y="314" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">夜半　席往前挪了半尺</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　鞍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 278 L724 278" stroke-width="0.12"/>
      <path d="M578 246 Q612 256 652 244" stroke-width="0.2"/>
      <path d="M584 232 Q612 244 644 232" stroke-width="0.3"/>
      <path d="M584 232 L578 206 Q582 198 592 200 Q596 209 590 226" stroke-width="0.3"/>
      <path d="M644 232 L650 206 Q656 198 664 203 Q664 213 652 228" stroke-width="0.3"/>
      <path d="M580 208 Q586 204 591 207" stroke-width="0.06"/>
      <path d="M650 207 Q656 203 661 207" stroke-width="0.06"/>
      <path d="M568 240 Q562 250 570 260" stroke-width="0.2"/>
      <path d="M658 238 Q664 248 658 258" stroke-width="0.2"/>
      <path d="M570 260 Q612 272 658 258" stroke-width="0.22"/>
      <path d="M594 228 Q612 238 632 228" stroke-width="0.05"/>
      <path d="M572 252 Q612 262 654 250" stroke-width="0.05"/>
      <path d="M638 254 L638 266" stroke-width="0.12"/>
      <path d="M626 266 L650 266 L648 272 L628 272 Z" stroke-width="0.12"/>
      <path d="M584 236 Q586 246 594 252 M644 234 Q642 244 636 250" stroke-width="0.03"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">鞍卸在地上　鞍橋還立著</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">鞍沒有壞　壞的是別的地方</text>
    <text x="618" y="294" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">地上的一副鞍</text>
    <text x="618" y="314" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">鞍比別人的高　墊了兩塊氈</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第三回　義理三事：湘水与岸、前移的半席、地上的一副鞍
</div>
</div>
"""


def a():
    return page("策缆席", "卷一 露台　第三回　策　纜　席", A_HTML, height=600, tip="三格：未展的策·船头的缆·坐隅的席")


def b():
    return page("水席鞍", "卷一 露台　第三回　水　席　鞍", B_HTML, height=600, tip="三格：湘水与岸·前移半席·地上的鞍")


FIGS = {"lu003-a-sanwu": a, "lu003-b-sanshi": b}
