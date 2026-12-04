# -*- coding: utf-8 -*-
"""WJ016《第十六回 昌邑 断粮道》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　营门</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M108 208 L108 272 M176 208 L176 272" stroke-width="0.32"/>
      <path d="M100 200 L184 200 L184 210 L100 210 Z" stroke-width="0.26"/>
      <path d="M104 252 L160 252 L160 268" stroke-width="0.24"/>
      <path d="M104 252 L104 268" stroke-width="0.12"/>
      <path d="M114 212 L146 206 L148 266 L116 270 Z" stroke-width="0.26"/>
      <path d="M122 211 L124 268 M132 209 L134 267" stroke-width="0.05"/>
      <circle cx="108" cy="236" r="3.4" stroke-width="0.12"/>
      <circle cx="176" cy="236" r="3.4" stroke-width="0.12"/>
      <path d="M112 208 L112 204 M172 208 L172 204" stroke-width="0.06"/>
      <path d="M110 262 L106 268 M174 262 L178 268" stroke-width="0.05"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">垒有门一　门内一曲</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">入门不见内　入者不敢疾行</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一座深壁的营门</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">门不开　惊自止</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　鹿角</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M336 268 L424 268" stroke-width="0.28"/>
      <path d="M344 268 L416 208" stroke-width="0.28"/>
      <path d="M416 268 L344 208" stroke-width="0.28"/>
      <path d="M410 206 L418 214" stroke-width="0.14"/>
      <path d="M338 206 L346 214" stroke-width="0.14"/>
      <path d="M374 240 L388 240" stroke-width="0.1"/>
      <path d="M340 264 L336 268 M420 264 L424 268" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">削木交置　尖外向</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">先触尖者　行必迟</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一副垒外的鹿角</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">垒不是给人看　是给人坐</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　望楼</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M592 272 L604 196 M644 272 L632 196" stroke-width="0.3"/>
      <path d="M592 250 L644 226 M644 250 L592 226" stroke-width="0.1"/>
      <path d="M596 214 L640 214" stroke-width="0.12"/>
      <path d="M598 210 L638 210 L638 216 L598 216 Z" stroke-width="0.24"/>
      <path d="M606 196 L606 172 M630 196 L630 172" stroke-width="0.26"/>
      <path d="M600 172 L636 172 L636 178 L600 178 Z" stroke-width="0.24"/>
      <path d="M596 172 L618 160 L640 172" stroke-width="0.26"/>
      <path d="M604 178 L604 210 M632 178 L632 210" stroke-width="0.14"/>
      <path d="M606 184 L630 184" stroke-width="0.06"/>
      <path d="M646 268 L666 244 M650 268 L670 244" stroke-width="0.14"/>
      <path d="M649 262 L667 262 M647 254 L669 254 M645 247 L671 247" stroke-width="0.06"/>
      <path d="M590 266 L596 272 M646 266 L640 272" stroke-width="0.05"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">楼高四丈　越垒见十里</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">十里之烟　十里之尘</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一处垒上的望楼</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">望者三处　最后一处在后</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十六回　名物三事：一座深壁的营门、一副垒外的鹿角、一处垒上的望楼
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　粟</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M132 218 Q114 232 117 251 Q119 268 141 270 Q163 268 165 251 Q168 232 150 218" stroke-width="0.3"/>
      <path d="M130 208 L152 208 L152 218 L130 218 Z" stroke-width="0.24"/>
      <path d="M126 212 L156 212" stroke-width="0.18"/>
      <path d="M130 212 L122 206 M152 212 L160 206" stroke-width="0.12"/>
      <path d="M122 240 Q141 250 160 240" stroke-width="0.06"/>
      <path d="M124 256 Q141 264 158 256" stroke-width="0.04"/>
      <path d="M132 246 L136 248 M146 252 L150 250" stroke-width="0.03"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一囊粟　系其口</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">粟尽则垒虚</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一囊军中之粟</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">守垒者守粟　不守勇</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　釜</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M352 226 Q344 258 380 266 Q416 258 408 226" stroke-width="0.3"/>
      <path d="M350 226 Q380 216 410 226" stroke-width="0.24"/>
      <path d="M346 226 L414 226" stroke-width="0.1"/>
      <path d="M352 228 Q342 236 352 246" stroke-width="0.16"/>
      <path d="M408 228 Q418 236 408 246" stroke-width="0.16"/>
      <path d="M358 240 Q380 250 402 240" stroke-width="0.05"/>
      <path d="M366 258 L370 266 M394 258 L390 266" stroke-width="0.05"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">釜在　而不举火</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">釜在道　则人已散</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一只空了的釜</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">饥至者无声</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　断道</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M528 242 L606 242" stroke-width="0.14"/>
      <path d="M650 242 L700 242" stroke-width="0.14"/>
      <path d="M528 266 L606 266" stroke-width="0.14"/>
      <path d="M650 266 L700 266" stroke-width="0.14"/>
      <path d="M528 250 L600 250" stroke-width="0.2"/>
      <path d="M656 250 L700 250" stroke-width="0.2"/>
      <path d="M528 258 L598 258" stroke-width="0.12"/>
      <path d="M658 258 L700 258" stroke-width="0.12"/>
      <path d="M606 242 L601 248 L607 254 L601 260 L606 266" stroke-width="0.2"/>
      <path d="M650 242 L655 248 L649 254 L655 260 L650 266" stroke-width="0.2"/>
      <path d="M616 250 L624 246 M628 258 L636 254 M620 262 L626 264" stroke-width="0.05"/>
      <path d="M610 244 Q618 240 626 244" stroke-width="0.03"/>
      <path d="M632 262 Q640 266 646 262" stroke-width="0.03"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">道断一处　可绕</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">数处断　无可绕</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一条断了的道</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">车止于道　粟止于车</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十六回　义理三事：一囊军中之粟、一只空了的釜、一条断了的道
</div>
</div>
"""


def a():
    return page("营门鹿角", "卷二 東市　第十六回　營門　鹿角　望樓", A_HTML, height=600, tip="三格：营门·鹿角·望楼")


def b():
    return page("粟釜断道", "卷二 東市　第十六回　粟　釜　斷道", B_HTML, height=600, tip="三格：一囊粟·一只空釜·一条断道")


FIGS = {"lu016-a-sanwu": a, "lu016-b-sanshi": b}
