# -*- coding: utf-8 -*-
"""WJ007《第七回 云中 尚书》图"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from figlib_page import page

A_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　册</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M96 192 L190 192 L190 258 L96 258 Z" stroke-width="0.3"/>
      <path d="M90 194 L96 192 M90 196 L90 256 L96 258" stroke-width="0.2"/>
      <path d="M86 198 L86 252 M82 202 L82 248" stroke-width="0.12"/>
      <path d="M96 200 L190 200 M96 252 L190 252" stroke-width="0.1"/>
      <path d="M104 210 L140 210 M104 218 L150 218 M104 226 L146 226 M104 234 L138 234 M104 242 L150 242" stroke-width="0.06"/>
      <path d="M160 208 L182 208 M160 216 L182 216 M160 224 L176 224 M160 232 L182 232 M160 240 L178 240" stroke-width="0.04"/>
      <path d="M112 192 L112 186 M124 192 L124 186 M136 192 L136 186" stroke-width="0.06"/>
      <path d="M110 186 L126 186 M134 186 L148 186" stroke-width="0.04"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一冊名籍　誰在誰去</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">寫到人　不寫到年</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">中郎署的名籍册</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一笔一笔　不写年岁</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　節</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 274 L484 274" stroke-width="0.12"/>
      <path d="M372 182 L372 268" stroke-width="0.3"/>
      <path d="M366 182 L378 182 L378 268 L366 268 Z" stroke-width="0.24"/>
      <path d="M366 194 L378 194 M366 256 L378 256" stroke-width="0.1"/>
      <ellipse cx="372" cy="178" rx="12" ry="3.5" stroke-width="0.2"/>
      <path d="M362 178 Q360 190 364 200 M368 180 Q366 194 370 204 M376 180 Q380 192 376 202 M384 178 Q388 188 384 198" stroke-width="0.12"/>
      <path d="M360 200 Q364 204 368 202 M384 198 Q386 202 382 204" stroke-width="0.05"/>
      <path d="M366 200 L378 200 M366 190 L378 190" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一節竹　上綴旄</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">持節者的話　算數</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">一根带旄的竹节</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">動的是旄　不動的是節</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　鼎</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M576 216 L664 216" stroke-width="0.32"/>
      <path d="M578 216 Q580 248 604 256 Q620 260 636 256 Q660 248 662 216" stroke-width="0.32"/>
      <path d="M578 216 Q574 206 582 202 Q590 200 590 210" stroke-width="0.24"/>
      <path d="M662 216 Q666 206 658 202 Q650 200 650 210" stroke-width="0.24"/>
      <path d="M598 258 L588 272 M620 261 L620 272 M642 258 L652 272" stroke-width="0.3"/>
      <path d="M584 230 Q620 236 656 230" stroke-width="0.06"/>
      <path d="M590 242 Q620 248 650 242" stroke-width="0.05"/>
      <path d="M576 216 L664 216" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">五日一椎牛　鼎在營中</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">吃的人　不只是兵</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">五日一杀的鼎</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一口鼎　三足兩耳</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第七回　名物三事：中郎署的名籍册、一根带旄的竹节、五日一杀的鼎
</div>
</div>
"""

B_HTML = r"""
<div style="max-width:820px;margin:0 auto">
<svg viewBox="0 30 760 364" preserveAspectRatio="xMidYMid meet" style="width:760px;max-width:100%;height:364px;display:block">
  <g>
    <rect x="28" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="42" y="84" font-size="10" fill="#8C2E23" stroke="none">一　閫</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M44 272 L238 272" stroke-width="0.12"/>
      <path d="M96 272 L96 186 L112 186 L112 272" stroke-width="0.26"/>
      <path d="M170 272 L170 186 L186 186 L186 272" stroke-width="0.26"/>
      <path d="M94 186 L114 186 L114 178 L94 178 Z" stroke-width="0.2"/>
      <path d="M168 186 L188 186 L188 178 L168 178 Z" stroke-width="0.2"/>
      <path d="M112 206 L170 206 L170 218 L112 218 Z" stroke-width="0.3"/>
      <path d="M118 210 L132 214" stroke-width="0.05"/>
      <path d="M150 210 L164 213" stroke-width="0.05"/>
      <path d="M138 206 L140 218" stroke-width="0.08"/>
      <path d="M112 218 L106 222 L106 228 M170 218 L176 222 L176 228" stroke-width="0.1"/>
      <path d="M90 272 L116 272 M166 272 L192 272" stroke-width="0.14"/>
    </g>
    <text x="141" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">門限一條橫木　高一寸</text>
    <text x="141" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">內是詔　外是糧</text>
    <text x="141" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">门限的一条横木</text>
    <text x="141" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">跨得過去　才說得進去</text>
  </g>

  <g>
    <rect x="266" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="280" y="84" font-size="10" fill="#8C2E23" stroke="none">二　符</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M280 272 L484 272" stroke-width="0.12"/>
      <path d="M310 208 L372 208 L372 262 L310 262 Z" stroke-width="0.28"/>
      <path d="M372 214 L378 208 L378 218 L372 226" stroke-width="0.2"/>
      <path d="M372 232 L378 226 L378 236 L372 244" stroke-width="0.2"/>
      <path d="M372 250 L378 244 L378 254 L372 260" stroke-width="0.2"/>
      <path d="M318 218 L350 218 M318 230 L344 230 M318 242 L350 242" stroke-width="0.05"/>
      <path d="M400 208 L462 208 L462 262 L400 262 Z" stroke-width="0.28"/>
      <path d="M400 214 L394 208 L394 218 L400 226" stroke-width="0.2"/>
      <path d="M400 232 L394 226 L394 236 L400 244" stroke-width="0.2"/>
      <path d="M400 250 L394 244 L394 254 L400 260" stroke-width="0.2"/>
      <path d="M412 218 L444 218 M412 230 L438 230 M412 242 L444 242" stroke-width="0.05"/>
      <path d="M384 236 L388 232" stroke-width="0.06"/>
    </g>
    <text x="380" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">一剖兩半　一半在伍</text>
    <text x="380" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">合得上　才算人</text>
    <text x="380" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">剖成两半的伍符</text>
    <text x="380" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">齒口相咬　差一寸不合</text>
  </g>

  <g>
    <rect x="504" y="62" width="228" height="280" fill="none" stroke="#B9B1A3"/>
    <text x="518" y="84" font-size="10" fill="#8C2E23" stroke="none">三　級</text>
    <g fill="none" stroke="#1B1A17" stroke-width="1.1">
      <path d="M512 272 L724 272" stroke-width="0.12"/>
      <path d="M566 194 L664 194 L664 258 L566 258 Z" stroke-width="0.28"/>
      <path d="M566 208 L664 208 M566 222 L664 222 M566 236 L664 236" stroke-width="0.1"/>
      <path d="M576 200 L576 205 M588 200 L588 205 M600 200 L600 205 M612 200 L612 205 M624 200 L624 205 M636 200 L636 205" stroke-width="0.14"/>
      <path d="M652 198 L656 206" stroke-width="0.06"/>
      <path d="M576 214 L576 219 M588 214 L588 219 M600 214 L600 219 M612 214 L612 219 M624 214 L624 219 M636 214 L636 219" stroke-width="0.14"/>
      <path d="M648 213 L648 220" stroke-width="0.06"/>
      <path d="M576 228 L576 233 M588 228 L588 233 M600 228 L600 233 M612 228 L612 233 M624 228 L624 233" stroke-width="0.14"/>
      <path d="M636 227 L636 234" stroke-width="0.26"/>
      <path d="M576 242 L576 247 M588 242 L588 247 M600 242 L600 247 M612 242 L612 247 M624 242 L624 247 M636 242 L636 247" stroke-width="0.14"/>
      <path d="M650 241 L650 248" stroke-width="0.06"/>
    </g>
    <text x="618" y="100" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">六個刻　一格是空的</text>
    <text x="618" y="112" text-anchor="middle" font-size="6" fill="#8C2E23" stroke="none">差的不是數　是位</text>
    <text x="618" y="292" text-anchor="middle" font-size="9" fill="#1B1A17" stroke="none">六级与册</text>
    <text x="618" y="312" text-anchor="middle" font-size="7.5" fill="#6B655C" stroke="none">一差六級　削爵罰作</text>
  </g>
</svg>
<div style="text-align:center;font-size:11.5px;color:#6B655C;margin-top:2px;letter-spacing:.5px">
第七回　義理三事：门限的一条横木、剖成两半的伍符、六级与册
</div>
</div>
"""


def a():
    return page("册节鼎", "卷一 露臺　第七回　冊　節　鼎", A_HTML, height=600, tip="三格：名籍册·竹节旄·鼎")


def b():
    return page("阃符级", "卷一 露臺　第七回　閫　符　級", B_HTML, height=600, tip="三格：门限·剖符·六级册")


FIGS = {"lu007-a-sanwu": a, "lu007-b-sanshi": b}
