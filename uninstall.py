#!/usr/bin/env python3
"""
Revert the Odysseus zh-CN overlay (file-patch method).

Usage:
    python uninstall.py [PATH_TO_ODYSSEUS]
"""
import os, sys, re

HERE = os.path.dirname(os.path.abspath(__file__))
MARK_START = "<!-- odysseus-zh-CN:start -->"
MARK_END = "<!-- odysseus-zh-CN:end -->"


def find_odysseus(arg):
    cands = []
    if arg:
        cands.append(os.path.abspath(arg))
    cands.append(os.getcwd())
    p = os.getcwd()
    for _ in range(5):
        p = os.path.dirname(p)
        cands.append(p)
    cands.append(HERE)
    for c in cands:
        if c and os.path.isfile(os.path.join(c, "static", "index.html")):
            return c
    return None


def strip(html_path):
    with open(html_path, "r", encoding="utf-8") as f:
        s = f.read()
    if MARK_START not in s:
        return
    pat = re.compile(re.escape(MARK_START) + r".*?" + re.escape(MARK_END) + r"\n?", re.S)
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(pat.sub("", s))
    print("  [ok] 移除注入:", os.path.basename(html_path))


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    root = find_odysseus(arg)
    if not root:
        print("找不到 Odysseus 目录。指定路径：python uninstall.py /path/to/odysseus")
        sys.exit(1)
    for name in ("index.html", "login.html"):
        hp = os.path.join(root, "static", name)
        if os.path.isfile(hp):
            strip(hp)
    js = os.path.join(root, "static", "js", "zh-CN.js")
    if os.path.isfile(js):
        os.remove(js)
        print("  [ok] 删除 zh-CN.js")
    print("已卸载汉化。刷新页面恢复英文。")


if __name__ == "__main__":
    main()
