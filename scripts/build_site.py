#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《润泽说 道可道之文景》站点构建

book/LU*.md  →  docs/hui/luNNN.html  +  docs/index.html  +  docs/book.html
写法约定：
  # 第一回　回目上句　回目下句
  > 卷一 鹿走　|　前二〇九年　|　回格：勢平·名隱·言曲
  正文段落（空行分隔）
  {{fig:lu001-a-sanwu|图一　泗水亭·赤霄剑·竹皮冠}}
  ## 史按
  末段为史按与回末问
"""
import os, re, glob, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK, DOCS = os.path.join(ROOT, "book"), os.path.join(ROOT, "docs")

CSS = """
:root{--ink:#22201C;--dark:#4A443B;--light:#B9B1A3;--red:#8C2E23;--gold:#A8843C;--paper:#F7F3E8}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);
 font-family:"Songti SC","Source Han Serif SC","Noto Serif CJK SC",serif;line-height:2.05}
.wrap{max-width:720px;margin:0 auto;padding:34px 24px 70px}
.crumb{font-size:13px;color:var(--dark);letter-spacing:1px;margin-bottom:22px}
.crumb a{color:var(--dark);text-decoration:none;border-bottom:1px solid var(--light)}
h1{font-size:24px;line-height:1.7;letter-spacing:2px;margin:0 0 14px;font-weight:600;text-align:center}
.meta{text-align:center;font-size:12.5px;color:var(--red);letter-spacing:1.5px;margin-bottom:8px}
.rule{border:0;border-top:1px solid var(--gold);opacity:.5;margin:18px 0 30px}
p{margin:0 0 1.15em;text-indent:2em;font-size:17px}
p.q{text-indent:0;margin:0 0 1.1em .8em;padding-left:1.5em;border-left:2px solid #D9C89A;color:#3B3630;font-size:16px;line-height:1.95}
p.break{text-indent:0;text-align:center;color:var(--light);letter-spacing:8px;margin:2em 0}
.fig{margin:26px 0 30px;border:1px solid var(--light);background:#FBF7EC}
.fig iframe{display:block;width:100%;border:0}
.cap{font-size:12.5px;color:var(--dark);letter-spacing:1px;padding:7px 10px;border-top:1px solid var(--light);text-align:center}
h2{font-size:15px;letter-spacing:3px;color:var(--red);margin:34px 0 12px;font-weight:600;
 border-left:3px solid var(--red);padding-left:9px}
.ask{border:1px solid var(--gold);background:#FBF7EC;padding:14px 16px;margin:28px 0 0;font-size:15px}
.ask b{color:var(--red);font-weight:600;letter-spacing:1px}
.nav{display:flex;justify-content:space-between;gap:12px;margin-top:44px;font-size:13.5px;flex-wrap:wrap}
.nav a{color:var(--red);text-decoration:none;border-bottom:1px solid var(--gold)}
.foot{text-align:center;font-size:11.5px;color:var(--light);margin-top:34px;letter-spacing:1px}
"""


def md_blocks(text):
    """极简 block 解析：段落 / 图 / 小节"""
    out, buf = [], []
    def flush():
        if buf:
            raw = "".join(buf)
            p = raw.strip()
            if p:
                if raw.startswith("　　") or raw.startswith("    "):
                    out.append(("q", p))
                elif p.strip() in ("◆", "＊", "· · ·"):
                    out.append(("break", ""))
                else:
                    out.append(("p", p))
            buf.clear()
    for line in text.splitlines():
        s = line.rstrip()
        m = re.match(r"\{\{fig:([^|]+)\|(.+)\}\}", s.strip())
        if m:
            flush(); out.append(("fig", (m.group(1), m.group(2)))); continue
        if s.startswith("## "):
            flush(); out.append(("h2", s[3:].strip())); continue
        if not s.strip():
            flush(); continue
        buf.append(s)
    flush()
    return out


def render_body(blocks):
    parts = []
    for kind, v in blocks:
        if kind == "p":
            parts.append("<p>%s</p>" % html.escape(v))
        elif kind == "q":
            parts.append('<p class="q">%s</p>' % html.escape(v))
        elif kind == "break":
            parts.append('<p class="break">◆</p>')
        elif kind == "h2":
            parts.append("<h2>%s</h2>" % html.escape(v))
        elif kind == "fig":
            key, cap = v
            parts.append(
                '<div class="fig"><iframe src="../assets/fig/%s.html" height="600" loading="lazy"></iframe>'
                '<div class="cap">%s</div></div>' % (key, html.escape(cap)))
    return "\n".join(parts)


def parse(path):
    raw = open(path, encoding="utf-8").read()
    lines = raw.splitlines()
    title = lines[0].lstrip("# ").strip()
    meta = ""
    rest = []
    for ln in lines[1:]:
        if not meta and ln.startswith(">"):
            meta = ln.lstrip("> ").strip(); continue
        rest.append(ln)
    return title, meta, "\n".join(rest)


def page(title, meta, body, prev=None, nxt=None, crumb=""):
    nav = []
    if prev:
        nav.append('<a href="%s">← %s</a>' % (prev[0], prev[1]))
    else:
        nav.append("<span></span>")
    if nxt:
        nav.append('<a href="%s">%s →</a>' % (nxt[0], nxt[1]))
    return f"""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}｜润泽说 道可道之文景</title><style>{CSS}</style></head><body>
<div class="wrap">{crumb}
<h1>{html.escape(title)}</h1><div class="meta">{html.escape(meta)}</div>
<hr class="rule">
{body}
<div class="nav">{"".join(nav)}</div>
<div class="foot">润泽说 道可道之文景　·　正文 CC BY-NC-SA 4.0</div>
</div></body></html>"""


CN = ["一","二","三","四","五","六","七","八","九","十",
      "十一","十二","十三","十四","十五","十六","十七","十八","十九","二十",
      "二十一","二十二","二十三","二十四","二十五","二十六","二十七","二十八","二十九","三十",
      "三十一","三十二","三十三","三十四","三十五","三十六","三十七","三十八","三十九","四十"]


def cn(n):
    return CN[n - 1] if 1 <= n <= len(CN) else str(n)


def main():
    files = sorted(glob.glob(os.path.join(BOOK, "LU*.md")))
    items = []
    for f in files:
        title, meta, body = parse(f)
        slug = os.path.basename(f)[:5].lower()
        items.append({"f": f, "title": title, "meta": meta,
                      "blocks": md_blocks(body), "slug": slug,
                      "short": title.split("　")[-1]})
    for i, it in enumerate(items):
        prev = (items[i - 1]["slug"] + ".html", "第%s回" % cn(i)) if i > 0 else None
        nxt = (items[i + 1]["slug"] + ".html", "第%s回" % cn(i + 2)) if i + 1 < len(items) else None
        crumb = '<div class="crumb"><a href="../index.html">目录</a>　/　正文　/　%s</div>' % html.escape(it["title"].split("　")[0])
        out = page(it["title"], it["meta"], render_body(it["blocks"]), prev, nxt, crumb)
        op = os.path.join(DOCS, "hui", it["slug"] + ".html")
        open(op, "w", encoding="utf-8").write(out)
        print("write hui/%s.html %d B" % (it["slug"], len(out.encode("utf-8"))))

    rows = "".join(
        '<li><a href="hui/%s.html">%s</a><span>%s</span></li>' % (it["slug"], html.escape(it["title"]), html.escape(it["meta"].split("|")[1].strip() if "|" in it["meta"] else ""))
        for it in items)
    idx = f"""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>润泽说 道可道之文景</title><style>{CSS}
.hero{{text-align:center;padding:26px 0 8px}}
.hero .t{{font-size:34px;letter-spacing:8px;line-height:1.6}}
.hero .s{{font-size:13px;color:var(--dark);letter-spacing:3px;margin-top:10px}}
.hero .r{{font-size:12.5px;color:var(--red);letter-spacing:2px;margin-top:8px}}
ul.toc{{list-style:none;padding:0;margin:34px 0 0}}
ul.toc li{{display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px;
 border-bottom:1px dotted var(--light);padding:11px 2px;font-size:16px}}
ul.toc a{{color:var(--ink);text-decoration:none;letter-spacing:1px}}
ul.toc a:hover{{color:var(--red)}}
ul.toc span{{font-size:12px;color:var(--red);letter-spacing:1px}}
.note{{font-size:13.5px;color:var(--dark);line-height:2;margin-top:26px;border-top:1px solid var(--light);padding-top:14px}}
</style></head><body><div class="wrap">
<div class="hero"><div class="t">文景</div><div class="s">润泽说 道可道</div>
<div class="r">卷一　露臺 — 卷二　東市　二十回</div></div>
<hr class="rule">
<ul class="toc">{rows or '<li><span>首回在写，未落盘</span></li>'}</ul>
<div class="note">读法：横看一回是一事，纵看一人是一条命。<br>
九维者——時（先中後）· 空（朝野塞）· 位（主從客）· 勢（盛平衰）· 德（正中險）· 謀（明暗無）· 情（親疏讎）· 名（顯隱削）· 言（直曲默）。<br>
每回末标「回格」，即此回所落之格；格一格二，皆为跃迁。</div>
<div class="foot">正文 CC BY-NC-SA 4.0　·　scripts MIT</div>
</div></body></html>"""
    open(os.path.join(DOCS, "index.html"), "w", encoding="utf-8").write(idx)
    print("write index.html")

    allb = "\n".join('<div style="page-break-after:always">%s<hr class="rule">%s</div>'
                     % ("<h1>%s</h1><div class=\"meta\">%s</div>" % (html.escape(it["title"]), html.escape(it["meta"]))
                        , render_body(it["blocks"])) for it in items)
    bk = f"""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>润泽说 道可道之文景 · 阅读版</title><style>{CSS}</style></head><body>
<div class="wrap"><h1>文景</h1><div class="meta">润泽说 道可道　·　二十回</div><hr class="rule">
{allb}</div></body></html>"""
    open(os.path.join(DOCS, "book.html"), "w", encoding="utf-8").write(bk)
    print("write book.html  %d B" % len(bk.encode("utf-8")))


if __name__ == "__main__":
    main()
