#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""小说图渲染：把 scripts/figs/<mod>.py 里的 FIGS 逐张写成 assets/fig/<key>.html

用法：python3 scripts/render_fig.py lu001        # 只渲一回
      python3 scripts/render_fig.py             # 全量
"""
import os, sys, importlib.util

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG = os.path.join(ROOT, "docs", "assets", "fig")
FIGS = os.path.join(ROOT, "scripts", "figs")


def load(modname):
    path = os.path.join(FIGS, modname + ".py")
    spec = importlib.util.spec_from_file_location(modname, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    os.makedirs(FIG, exist_ok=True)
    names = sys.argv[1:] or [f[:-3] for f in sorted(os.listdir(FIGS)) if f.endswith(".py")]
    total = 0
    for n in names:
        m = load(n)
        for key, fn in m.FIGS.items():
            html = fn()
            out = os.path.join(FIG, key + ".html")
            with open(out, "w", encoding="utf-8") as f:
                f.write(html)
            print("write %-22s %d KB" % (key, len(html.encode("utf-8")) // 1024))
            total += 1
    print("done %d figs" % total)


if __name__ == "__main__":
    main()
