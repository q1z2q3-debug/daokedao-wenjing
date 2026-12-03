# -*- coding: utf-8 -*-
"""WJ012《第十二回 削 削藩》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　削刀</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M76 230 L114 233 L114 241 L76 244 Z" stroke-width="0.3"/>
      <path d="M80 233 L110 235 M80 240 L110 239" stroke-width="0.06"/>
      <path d="M114 233 L186 237 L186 241 L114 241 Z" stroke-width="0.3"/>
      <path d="M186 237 L196 239 L186 241" stroke-width="0.24"/>
      <path d="M118 236 L182 239" stroke-width="0.03"/>
      <path d="M92 232 L94 244 M104 232 L104 243" stroke-width="0.05"/>
      <path d="M174 234 L176 241" stroke-width="0.04"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">刃薄　入木浅</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">只去墨　不去木</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一柄削牍的刀</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">字从刀　事亦从刀始</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　诏版</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M310 196 L440 196 L440 264 L310 264 Z" stroke-width="0.3"/>
      <path d="M316 202 L434 202 M316 258 L434 258" stroke-width="0.06"/>
      <path d="M310 218 L440 218" stroke-width="0.1"/>
      <path d="M324 208 L328 214 M342 208 L346 214 M360 208 L364 214 M378 208 L382 214 M394 208 L398 214 M408 208 L412 214" stroke-width="0.05"/>
      <path d="M324 226 L328 232 M342 226 L346 232 M378 226 L382 232 M394 226 L398 232 M408 226 L412 232" stroke-width="0.05"/>
      <path d="M330 250 Q346 244 360 250 Q374 256 390 250 M330 256 Q346 250 360 256 Q374 262 390 256" stroke-width="0.06"/>
      <path d="M352 188 L394 188 L394 204 L352 204 Z" stroke-width="0.22"/>
      <path d="M358 192 L364 200 L372 192 L378 200 L386 192 L390 198" stroke-width="0.14"/>
      <path d="M348 196 L310 200 M398 196 L440 200" stroke-width="0.05"/>
      <path d="M306 264 L444 264" stroke-width="0.12"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">版长二尺　字大如指</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">泥上有印　印文向下</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一版封泥的诏</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">制诏　如律令　中不可增一字</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　郡图</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M548 190 L688 190 L688 264 L548 264 Z" stroke-width="0.3"/>
      <path d="M554 196 L682 196 M554 258 L682 258" stroke-width="0.06"/>
      <path d="M600 196 L596 226 L604 258" stroke-width="0.24" stroke="#8C2E23"/>
      <path d="M640 196 L644 232 L636 258" stroke-width="0.24" stroke="#8C2E23"/>
      <path d="M554 226 L596 226 M604 226 L644 232 M636 226 L682 226" stroke-width="0.1" stroke="#8C2E23"/>
      <path d="M556 240 L600 240 M600 244 L640 244 M640 246 L680 246" stroke-width="0.05" stroke="#8C2E23"/>
      <path d="M566 210 L570 216 M586 214 L590 220 M612 206 L616 212 M628 214 L632 220 M652 206 L656 212 M670 214 L674 220" stroke-width="0.05"/>
      <path d="M548 264 L688 264" stroke-width="0.12"/>
      <path d="M600 190 L596 184 M640 190 L644 184" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">朱线分界　界内书郡名</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">界外留白　留白是未定</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一幅朱界的郡图</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">界一移　县随界去</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十二回　名物三事：一柄削牍的刀、一版封泥的诏、一幅朱界的郡图
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　薄牍</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M94 192 L188 192 L188 264 L94 264 Z" stroke-width="0.3"/>
      <path d="M100 198 L182 198 M100 258 L182 258" stroke-width="0.05"/>
      <path d="M106 212 L108 216 L106 220 M106 228 L108 232 L106 236 M106 244 L108 248" stroke-width="0.09"/>
      <path d="M148 206 L150 210 L148 214 M148 220 L150 224 L148 228 M148 234 L150 238 L148 242 M148 248 L150 252" stroke-width="0.09"/>
      <path d="M168 206 L170 210 L168 214 M168 220 L170 224 L168 228 M168 234 L170 238 L168 242" stroke-width="0.09"/>
      <path d="M118 206 L126 210 L134 206 M118 214 L126 218 L134 214" stroke-width="0.03"/>
      <path d="M118 240 L126 244 L134 240" stroke-width="0.03"/>
      <path d="M138 200 L140 254" stroke-width="0.02"/>
      <path d="M100 246 L134 246 M154 250 L182 250" stroke-width="0.02"/>
      <path d="M94 264 L188 264" stroke-width="0.14"/>
      <path d="M120 262 L128 258 M160 262 L166 258" stroke-width="0.05"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">刮三遍　木已薄</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">字不在　纹与薄在</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一块刮薄了的木牍</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">举向日　光从薄处过</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　盌</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M328 224 Q326 246 344 256 Q380 266 414 256 Q432 246 430 224 Z" stroke-width="0.3"/>
      <path d="M324 224 L434 224" stroke-width="0.2"/>
      <path d="M328 232 Q344 240 380 240 Q414 240 430 232" stroke-width="0.05"/>
      <path d="M338 248 Q380 258 420 248" stroke-width="0.08"/>
      <path d="M330 224 Q380 234 430 224" stroke-width="0.06"/>
      <path d="M346 258 L342 262 M412 258 L416 262" stroke-width="0.14"/>
      <path d="M376 262 L384 262" stroke-width="0.1"/>
      <path d="M352 254 Q368 258 386 258 Q402 257 410 253" stroke-width="0.04"/>
      <path d="M362 240 Q372 244 384 243 Q396 242 402 238" stroke-width="0.04"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">盌空　底有一圈渍</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">不书其药　不书其时</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一只空药盌</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">史书三字　饮药死</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　解印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M588 220 L660 220 L660 264 L588 264 Z" stroke-width="0.3"/>
      <path d="M594 226 L654 226" stroke-width="0.06"/>
      <path d="M594 250 L654 250 M594 256 L654 256" stroke-width="0.06"/>
      <path d="M600 234 L614 234 M620 234 L634 234 M640 234 L650 234" stroke-width="0.14"/>
      <path d="M600 242 L610 242 M618 242 L628 242 M636 242 L648 242" stroke-width="0.1"/>
      <path d="M606 220 L606 206 M642 220 L642 206" stroke-width="0.2"/>
      <path d="M606 206 Q606 198 618 198 L630 198 Q642 198 642 206" stroke-width="0.2"/>
      <path d="M610 202 L638 202" stroke-width="0.04"/>
      <path d="M588 264 L660 264" stroke-width="0.16"/>
      <path d="M584 236 Q576 244 578 254 M664 236 Q672 244 670 254" stroke-width="0.06"/>
      <path d="M574 258 Q572 264 578 266 M674 258 Q676 264 670 266" stroke-width="0.03"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">旧印解下　新印在案</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">两印并列　一文一武</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一方解下的郡守印</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">东海郡　属汉　六字</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十二回　义理三事：一块刮薄了的木牍、一只空药盌、一方解下的郡守印
</div>
</div>
"""


def a():
    return page("刀诏图", "卷二 東市　第十二回　削刀　诏版　郡图", A_HTML, height=600, tip="三格：削刀·诏版·郡图")


def b():
    return page("牍盌印", "卷二 東市　第十二回　薄牍　盌　解印", B_HTML, height=600, tip="三格：薄牍·药盌·解印")


FIGS = {"lu012-a-sanwu": a, "lu012-b-sanshi": b}
