#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""文景 · 发布流水线

    python3 scripts/luzou.py build            建站并逐回核数（iframe=2、字数、节数）
    python3 scripts/luzou.py figs [lu00N]     渲图＋抽 SVG＋check_fig
    python3 scripts/luzou.py links <N>        现算四条链接（页、图一二、raw）
    python3 scripts/luzou.py publish "<msg>"  build → git → push → 验链
    python3 scripts/luzou.py verify           仅验链（重试）
    python3 scripts/luzou.py new <N>          生成第 N 回母本与图模块骨架
"""
import os, re, sys, json, time, glob, html, subprocess, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
BOOK = os.path.join(ROOT, "book")
SITE = "https://q1z2q3-debug.github.io/daokedao-wenjing"
RAW = "https://raw.githubusercontent.com/q1z2q3-debug/daokedao-wenjing/main/book/"


def sh(cmd, cwd=ROOT, check=True):
    r = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)
    if check and r.returncode:
        print(r.stdout, r.stderr)
        raise SystemExit("fail: " + cmd)
    return r.stdout.strip()


# ---------- build ----------
def build(verbose=True):
    sh("python3 scripts/build_site.py")
    rows = []
    for f in sorted(glob.glob(os.path.join(BOOK, "LU*.md"))):
        slug = os.path.basename(f)[:5].lower()
        page = os.path.join(DOCS, "hui", slug + ".html")
        if not os.path.exists(page):
            rows.append((slug, "NO PAGE", 0, 0)); continue
        s = open(page, encoding="utf-8").read()
        ifr = s.count("<iframe")
        secs = s.count('<h2')
        txt = re.sub(r"\s", "", open(f, encoding="utf-8").read())
        n = len(re.sub(r"[\s#>|（）()]", "", txt))
        flag = "" if (ifr == 2 and n >= 5400) else "  ← 需看"
        rows.append((slug, "%d字" % n, secs, ifr, flag))
    if verbose:
        for r in rows:
            print("  %-7s %-7s 節%2s 圖%d%s" % r)
    bad = [r for r in rows if len(r) > 4 and r[4]]
    if bad:
        print("  注意：%d 回未达体例（iframe 须 2、字数 ≥ 5,400）" % len(bad))
    return rows


# ---------- figs ----------
def figs(mods=None):
    names = mods or [os.path.basename(f)[:-3] for f in sorted(glob.glob(os.path.join(ROOT, "scripts", "figs", "*.py")))]
    for m in names:
        print(sh("python3 scripts/render_fig.py " + m))
        for key in re.findall(r'"([a-z0-9\-]+)": ', open(os.path.join(ROOT, "scripts", "figs", m + ".py"), encoding="utf-8").read().split("FIGS = ")[-1]):
            p = os.path.join(DOCS, "assets", "fig", key + ".html")
            if not os.path.exists(p):
                print("  missing", key); continue
            s = open(p, encoding="utf-8").read()
            svg = s[s.find("<svg"):s.find("</svg>") + 6]
            tmp = "/tmp/%s.svg" % key
            open(tmp, "w", encoding="utf-8").write(svg)
            r = subprocess.run(["python3", "scripts/check_fig.py", tmp], cwd=ROOT, capture_output=True, text=True)
            print("  " + r.stdout.strip())


# ---------- links ----------
def links(n):
    slug = "lu%03d" % n
    md = glob.glob(os.path.join(BOOK, "LU%03d-*.md" % n))
    name = os.path.basename(md[0]) if md else "LU%03d-第N回.md" % n
    out = {
        "页": "%s/hui/%s.html" % (SITE, slug),
        "圖一": "%s/assets/fig/%s-a-sanwu.html" % (SITE, slug),
        "圖二": "%s/assets/fig/%s-b-sanshi.html" % (SITE, slug),
        "源文": RAW + urllib.parse.quote(name),
        "閱讀版": "%s/book.html" % SITE,
    }
    for k, v in out.items():
        print("%-4s %s" % (k, v))
    return out


# ---------- verify ----------
def probe(u, tries=6, gap=8):
    for i in range(tries):
        try:
            r = urllib.request.urlopen(u, timeout=20)
            return r.getcode()
        except Exception:
            time.sleep(gap)
    return "ERR"


def verify(n=None):
    if n:
        urls = list(links(n).values())
    else:
        urls = [SITE + "/", SITE + "/book.html"]
    ok = True
    for u in urls:
        c = probe(u)
        print(c, u)
        ok = ok and c == 200
    return ok


# ---------- publish ----------
def publish(msg):
    build()
    sh("git add -A")
    r = subprocess.run("git diff --cached --quiet", shell=True, cwd=ROOT)
    if r.returncode != 0:
        sh('git commit -q -m "%s"' % msg.replace('"', "'"))
        sh("git push -q origin main")
        print("  pushed:", sh("git log --oneline -1"))
    else:
        print("  no change to commit")
    time.sleep(50)
    verify()


# ---------- new ----------
CN40 = ["一","二","三","四","五","六","七","八","九","十","十一","十二","十三","十四","十五","十六","十七","十八","十九","二十","二十一","二十二","二十三","二十四","二十五","二十六","二十七","二十八","二十九","三十","三十一","三十二","三十三","三十四","三十五","三十六","三十七","三十八","三十九","四十"]

TITLES = {1:("元年","除相坐"),2:("薄昭","一将军"),3:("贾生","长沙"),4:("淮南","迁蜀"),5:("露台","百金"),6:("缇萦","除肉刑"),7:("云中","魏尚"),8:("细柳","军门"),9:("谷","入粟拜爵"),10:("遗诏","薄葬"),11:("博局","吴太子"),12:("削","削藩"),13:("七国","反书"),14:("东市","斩错"),15:("睢阳","梁王守"),16:("昌邑","断粮道"),17:("栗","废太子"),18:("临江","中尉"),19:("梁","分国"),20:("后元","崩与立")}


def new(n):
    slug = "lu%03d" % n
    t = TITLES.get(n, ("待題", "待題"))
    name = "LU%03d-第%s回-%s.md" % (n, CN40[n-1], t[0])
    path = os.path.join(BOOK, name)
    if os.path.exists(path):
        print("exists", path); return
    open(path, "w", encoding="utf-8").write(
        "# 第%s回　%s　%s\n\n> 卷一 長樂　|　年月　|　回格：勢平·名隱·言曲\n\n## 一　%s\n\n（正文）\n\n## 史按\n\n（所據卷次、虛構處）\n\n## 一問\n\n（不答）\n"
        % (CN40[n-1], t[0], t[1], t[1]))
    print("write", path)


if __name__ == "__main__":
    a = sys.argv[1:]
    cmd = a[0] if a else "build"
    if cmd == "build":
        build()
    elif cmd == "figs":
        figs(a[1:] or None)
    elif cmd == "links":
        links(int(a[1]))
    elif cmd == "verify":
        verify(int(a[1]) if len(a) > 1 else None)
    elif cmd == "publish":
        publish(a[1] if len(a) > 1 else "update")
    elif cmd == "new":
        new(int(a[1]))
    else:
        print(__doc__)
