# -*- coding: utf-8 -*-
"""WJ009《第九回 穀 一斗一升》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　耒</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M136 258 L136 176" stroke-width="0.24"/>
      <path d="M130 176 L142 176" stroke-width="0.3"/>
      <path d="M108 196 L174 196 L174 204 L108 204 Z" stroke-width="0.26"/>
      <path d="M108 196 Q104 192 108 186 M174 200 Q180 196 176 190" stroke-width="0.08"/>
      <path d="M128 262 L146 262 L158 244 L140 240 Z" stroke-width="0.3"/>
      <path d="M146 262 L162 264 L158 246" stroke-width="0.18"/>
      <path d="M140 240 L132 236" stroke-width="0.1"/>
      <path d="M136 214 L136 254" stroke-width="0.04"/>
      <path d="M116 200 L120 200 M164 200 L168 200" stroke-width="0.05"/>
      <path d="M118 258 Q120 250 128 250" stroke-width="0.06"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">柄用桑　頭用鐵</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一推三寸　淺淺一道</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一柄木耒</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">耒是柄　耜是頭</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　斗</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 274 L484 274" stroke-width="0.12"/>
      <path d="M330 200 L440 200 L424 258 L346 258 Z" stroke-width="0.3"/>
      <ellipse cx="380" cy="200" rx="52" ry="8" stroke-width="0.26"/>
      <path d="M334 206 L434 206" stroke-width="0.06"/>
      <path d="M348 214 L348 254 M380 214 L380 254 M412 214 L412 254" stroke-width="0.05"/>
      <path d="M346 258 L424 258" stroke-width="0.14"/>
      <path d="M320 190 Q380 182 448 192" stroke-width="0.24"/>
      <path d="M320 190 L314 186 L318 182" stroke-width="0.12"/>
      <path d="M352 200 L352 194 M380 200 L380 194 M408 200 L408 194" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">十斗一石　一斗十升</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一日校一次　斗要對得上</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一只官斗</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">斗上橫一木　叫概</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　囷</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M576 252 L576 214 Q618 200 660 214 L660 252" stroke-width="0.3"/>
      <ellipse cx="618" cy="252" rx="42" ry="10" stroke-width="0.26"/>
      <path d="M576 214 Q618 222 660 214" stroke-width="0.2"/>
      <path d="M590 216 L590 256 M606 218 L606 258 M634 218 L634 258 M650 216 L650 256" stroke-width="0.1"/>
      <path d="M596 226 L596 256 M618 228 L618 260 M640 226 L640 256" stroke-width="0.04"/>
      <path d="M594 200 L618 186 L642 200" stroke-width="0.26"/>
      <path d="M600 198 Q618 192 636 198" stroke-width="0.1"/>
      <path d="M618 186 L618 180" stroke-width="0.12"/>
      <path d="M608 240 L628 240 L628 258 L608 258 Z" stroke-width="0.16"/>
      <path d="M612 244 L612 254 M624 244 L624 254" stroke-width="0.05"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">圓倉用篾　篾外抹泥</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">泥乾封縫　縫裡藏穀</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一座囷</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">囷是圓倉　上有頂</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第九回　名物三事：一柄木耒、一只官斗、一座囷
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　溝</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 274 L238 274" stroke-width="0.16"/>
      <path d="M58 240 Q84 232 110 238 Q136 244 162 236 Q188 230 224 234" stroke-width="0.22"/>
      <path d="M58 246 Q84 238 110 244 Q136 250 162 242 Q188 236 224 240" stroke-width="0.12"/>
      <path d="M58 254 Q86 248 112 252 Q140 256 166 250 Q192 244 224 248" stroke-width="0.22"/>
      <path d="M58 260 Q86 254 112 258 Q140 262 166 256 Q192 250 224 254" stroke-width="0.12"/>
      <path d="M58 264 Q86 260 112 264 Q140 268 166 262 Q192 256 224 260" stroke-width="0.2"/>
      <path d="M66 240 L70 246 M92 236 L96 242 M120 242 L124 248 M150 240 L154 246 M178 234 L182 240 M206 236 L210 242" stroke-width="0.06"/>
      <path d="M70 254 L74 260 M100 252 L104 258 M128 256 L132 262 M158 252 L162 258 M184 248 L188 254 M210 250 L214 256" stroke-width="0.06"/>
      <path d="M66 264 L70 268 M96 262 L100 266 M124 266 L128 270 M152 262 L156 266 M180 258 L184 262 M204 260 L208 264" stroke-width="0.05"/>
      <path d="M54 238 Q58 234 64 236 M220 232 Q226 228 232 232" stroke-width="0.08"/>
      <path d="M56 234 L56 268 M226 232 L226 262" stroke-width="0.05"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">三耒三道　都是淺的</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">天子不用牛　溝就不深</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">籍田的一道浅沟</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">留在地裡　過一個冬</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　券</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M312 206 L352 206 L352 262 L312 262 Z" stroke-width="0.28"/>
      <path d="M352 214 L358 208 L358 218 L352 226" stroke-width="0.2"/>
      <path d="M352 232 L358 226 L358 236 L352 244" stroke-width="0.2"/>
      <path d="M318 216 L344 216 M318 228 L338 228 M318 240 L344 240" stroke-width="0.05"/>
      <path d="M424 206 L464 206 L464 262 L424 262 Z" stroke-width="0.28"/>
      <path d="M424 214 L418 208 L418 218 L424 226" stroke-width="0.2"/>
      <path d="M424 232 L418 226 L418 236 L424 244" stroke-width="0.2"/>
      <path d="M432 216 L458 216 M432 228 L452 228 M432 240 L458 240" stroke-width="0.05"/>
      <path d="M354 226 L366 222 M354 240 L366 236" stroke-width="0.1"/>
      <path d="M358 208 L358 206 M418 208 L418 206" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">剖口是斜齒　對不上就是偽</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一級之券　六百石</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一级爵的券</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一半給本人　一半在官</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　詔</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M556 184 L676 184 L676 258 L556 258 Z" stroke-width="0.28"/>
      <path d="M562 192 L670 192" stroke-width="0.06"/>
      <path d="M616 206 L616 236" stroke-width="0.3"/>
      <path d="M598 218 L636 218" stroke-width="0.3"/>
      <path d="M602 204 L612 214 M632 204 L622 214" stroke-width="0.2"/>
      <path d="M568 198 L578 198 M568 204 L578 204" stroke-width="0.04"/>
      <path d="M650 198 L662 198 M650 204 L662 204" stroke-width="0.04"/>
      <path d="M600 240 L632 240 L632 252 L600 252 Z" stroke-width="0.14"/>
      <path d="M604 244 L608 249 M612 244 L616 249 M620 244 L624 249 M628 244 L628 249" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一版一字　字是「半」</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">半是減　除是全免</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">诏版上的半字</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">半與除　只差一筆</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第九回　義理三事：籍田的一道浅沟、一级爵的券、诏版上的半字
</div>
</div>
"""


def a():
    return page("耒斗囷", "卷一 露臺　第九回　耒　斗　囷", A_HTML, height=600, tip="三格：耒·官斗·囷")


def b():
    return page("沟券诏", "卷一 露臺　第九回　溝　券　詔", B_HTML, height=600, tip="三格：籍田沟·爵券·诏版")


FIGS = {"lu009-a-sanwu": a, "lu009-b-sanshi": b}
