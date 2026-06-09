#!/usr/bin/env python3
"""
Install the Odysseus zh-CN overlay (file-patch method).

Usage:
    python install.py [PATH_TO_ODYSSEUS]

If PATH is omitted, it looks for ./static/index.html, then the current
directory's parents. Safe to re-run (idempotent). Revert with uninstall.py.
"""
import os, sys, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
MARK_START = "<!-- odysseus-zh-CN:start -->"
MARK_END = "<!-- odysseus-zh-CN:end -->"
SNIPPET = (
    MARK_START + "\n"
    '<script defer src="/static/js/zh-CN.js"></script>\n'
    + MARK_END + "\n"
)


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


def inject(html_path):
    with open(html_path, "r", encoding="utf-8") as f:
        s = f.read()
    if MARK_START in s:
        print("  [skip] 已注入:", os.path.basename(html_path))
        return
    if "</head>" in s:
        s = s.replace("</head>", SNIPPET + "</head>", 1)
    else:
        s = SNIPPET + s
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(s)
    print("  [ok]   注入:", os.path.basename(html_path))


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    root = find_odysseus(arg)
    if not root:
        print("找不到 Odysseus 安装目录。")
        print("把本仓库放进 odysseus 文件夹后运行，或指定路径：")
        print("  python install.py /path/to/odysseus")
        sys.exit(1)
    print("Odysseus:", root)

    src = os.path.join(HERE, "zh-CN.js")
    if not os.path.isfile(src):
        print("缺少 zh-CN.js —— 先到 src/ 运行 `python build.py` 生成。")
        sys.exit(1)

    static_js = os.path.join(root, "static", "js")
    os.makedirs(static_js, exist_ok=True)
    shutil.copy2(src, os.path.join(static_js, "zh-CN.js"))
    print("  [ok]   拷入 zh-CN.js ->", static_js)

    for name in ("index.html", "login.html"):
        hp = os.path.join(root, "static", name)
        if os.path.isfile(hp):
            inject(hp)

    print("\n完成！刷新 http://localhost:7000 即可看到中文。")
    print("关闭汉化：浏览器控制台运行  localStorage.setItem('odysseusZh','off')  再刷新。")
    print("odysseus 更新后界面变回英文 = 重新跑一次  python install.py  即可。")


if __name__ == "__main__":
    main()
