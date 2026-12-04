# -*- coding: utf-8 -*-
"""WJ013《第十三回 七国 反书》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　帛書</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M86 194 L196 194 L196 262 L86 262 Z" stroke-width="0.3"/>
      <path d="M92 200 L190 200 M92 256 L190 256" stroke-width="0.05"/>
      <path d="M100 210 L100 250 M108 210 L108 250 M116 210 L116 250 M124 210 L124 250 M140 210 L140 250 M148 210 L148 250 M156 210 L156 250 M172 210 L172 250 M180 210 L180 250" stroke-width="0.04"/>
      <path d="M102 216 L106 216 M102 224 L106 224 M102 232 L106 232 M110 218 L114 218 M110 226 L114 226 M110 234 L114 234 M118 216 L122 216 M118 226 L122 226 M142 218 L146 218 M142 228 L146 228 M150 216 L154 216 M150 224 L154 224 M158 218 L162 218 M158 228 L162 228 M174 216 L178 216 M174 226 L178 226" stroke-width="0.02"/>
      <path d="M86 194 L86 188 M196 194 L196 188 M86 262 L86 266 M196 262 L196 266" stroke-width="0.04"/>
      <path d="M196 194 Q208 196 206 208 Q204 218 194 216" stroke-width="0.14"/>
      <path d="M198 202 Q202 208 198 214" stroke-width="0.04"/>
      <path d="M88 196 L94 202 M188 258 L182 252" stroke-width="0.05"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一幅容千言　字密</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">起于礼　落于请</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一幅反书的白帛</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">敬问　幸教寡人　中间才是事</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　節</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M376 268 L384 268 L382 206 L378 206 Z" stroke-width="0.28"/>
      <path d="M376 268 L376 204 L380 196 L384 204 L384 268" stroke-width="0.3"/>
      <circle cx="380" cy="196" r="5" stroke-width="0.22"/>
      <path d="M372 208 L388 208 M371 214 L389 214" stroke-width="0.14"/>
      <path d="M376 208 Q374 226 372 240 M380 208 Q380 228 380 244 M384 208 Q386 226 388 240" stroke-width="0.16"/>
      <path d="M372 240 Q370 246 374 248 M380 244 Q380 250 382 252 M388 240 Q390 246 386 248" stroke-width="0.08"/>
      <path d="M378 250 L382 250 M377 258 L382 258" stroke-width="0.04"/>
      <path d="M376 200 L376 194 M384 200 L384 194" stroke-width="0.03"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一使一国　一使一节</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">节在使手　符在王手</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一柄使者之节</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">十余辈各持一书</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　纜樁</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M596 264 L600 208 L614 208 L618 264" stroke-width="0.3"/>
      <path d="M600 208 Q607 202 614 208" stroke-width="0.24"/>
      <path d="M604 218 L610 218 M603 232 L611 232 M602 246 L612 246" stroke-width="0.05"/>
      <path d="M600 226 Q588 232 586 244 Q590 254 600 256" stroke-width="0.18"/>
      <path d="M614 226 Q628 234 626 246 Q622 256 614 256" stroke-width="0.18"/>
      <path d="M588 240 Q592 244 588 250 M624 242 Q620 246 624 252" stroke-width="0.05"/>
      <path d="M596 264 L618 264" stroke-width="0.14"/>
      <path d="M600 204 L600 196 M614 204 L614 196" stroke-width="0.04"/>
      <path d="M634 250 Q648 244 660 250 Q672 256 682 250" stroke-width="0.03"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">渡淮者舟数十</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">舟上载车　车不卸</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一根淮上的缆桩</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">桩入土三尺　缆绕两匝</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十三回　名物三事：一幅反书的白帛、一柄使者之节、一根淮上的缆桩
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　名錄</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M84 192 L198 192 L198 264 L84 264 Z" stroke-width="0.3"/>
      <path d="M90 198 L192 198 M90 258 L192 258" stroke-width="0.05"/>
      <path d="M104 206 L138 206 M104 216 L138 216 M104 226 L138 226 M104 236 L138 236 M104 246 L138 246" stroke-width="0.1"/>
      <path d="M146 206 L176 206 M146 216 L176 216 M146 226 L176 226 M146 236 L176 236 M146 246 L176 246" stroke-width="0.1"/>
      <path d="M108 210 L134 210 M108 220 L134 220 M108 230 L134 230 M108 240 L134 240 M108 250 L134 250" stroke-width="0.02"/>
      <path d="M150 210 L172 210 M150 220 L172 220 M150 230 L172 230 M150 240 L172 240 M150 250 L172 250" stroke-width="0.02"/>
      <path d="M104 206 L96 206 M104 226 L96 226 M104 246 L96 246" stroke-width="0.06"/>
      <path d="M146 206 L184 206 M146 226 L184 226 M146 246 L184 246" stroke-width="0.06"/>
      <path d="M84 264 L198 264" stroke-width="0.14"/>
      <path d="M84 192 L84 186 M198 192 L198 186" stroke-width="0.04"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">七名并列　如七枚棋子</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">反者半　不足言天下</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一版列七国名的木牍</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">吴楚赵　胶西胶东菑川济南</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　印</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M344 234 L420 234 L420 264 L344 264 Z" stroke-width="0.3"/>
      <path d="M350 240 L414 240" stroke-width="0.06"/>
      <path d="M352 246 L410 246 M352 254 L410 254" stroke-width="0.12"/>
      <path d="M360 249 L374 249 M382 249 L396 249" stroke-width="0.08"/>
      <path d="M344 264 L420 264" stroke-width="0.16"/>
      <path d="M362 234 L362 220 M402 234 L402 220" stroke-width="0.2"/>
      <path d="M362 220 Q362 212 374 212 L390 212 Q402 212 402 220" stroke-width="0.2"/>
      <path d="M366 216 L398 216" stroke-width="0.04"/>
      <path d="M340 240 Q332 248 334 258 M424 240 Q432 248 430 258" stroke-width="0.06"/>
      <path d="M330 264 Q374 268 434 264" stroke-width="0.03"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">削爵先夺其名</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">名去　则兵为盗</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一方吴王之印</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none"> 印在　不认诏　印解　国即空</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　關</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M556 196 L684 196 L684 204 L556 204 Z" stroke-width="0.3"/>
      <path d="M560 204 L560 264 M574 204 L574 264" stroke-width="0.3"/>
      <path d="M664 204 L664 264 M676 204 L676 264" stroke-width="0.3"/>
      <path d="M560 264 L574 264 M664 264 L676 264" stroke-width="0.16"/>
      <path d="M642 204 L630 262 L572 262 L574 204 Z" stroke-width="0.26"/>
      <path d="M636 210 L628 256" stroke-width="0.03"/>
      <circle cx="634" cy="212" r="4.4" stroke-width="0.16"/>
      <circle cx="628" cy="252" r="4.4" stroke-width="0.16"/>
      <path d="M640 212 L648 212 M634 256 L642 256" stroke-width="0.08"/>
      <path d="M556 200 L548 200 M684 200 L692 200" stroke-width="0.04"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">关开而不闭</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">闭者　反者疑</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一道关门的门枢</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">枢在　门可开　枢断则门死</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第十三回　义理三事：一版列七国名的木牍、一方吴王之印、一道关门的门枢
</div>
</div>
"""


def a():
    return page("帛节桩", "卷二 東市　第十三回　帛書　節　纜樁", A_HTML, height=600, tip="三格：帛书·节·缆桩")


def b():
    return page("錄印樞", "卷二 東市　第十三回　名錄　印　關樞", B_HTML, height=600, tip="三格：名录·王印·门枢")


FIGS = {"lu013-a-sanwu": a, "lu013-b-sanshi": b}
