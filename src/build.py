# Regenerate ../zh-CN.js and ../odysseus-zh.user.js from the engine template + zh-parts/*.json.
# Run:  python build.py   (or: py -3.12 build.py)
import json, glob, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PARTS = os.path.join(HERE, "zh-parts")
TEMPLATE = os.path.join(HERE, "zh-CN.template.js")
OUT_JS = os.path.join(ROOT, "zh-CN.js")
OUT_US = os.path.join(ROOT, "odysseus-zh.user.js")
VERSION = "1.0.0"
GH = "https://github.com/xing0325/odysseus-zh-CN"

merged = {}
# sorted() => 00_base.json wins on conflicts (curated core terms).
for path in sorted(glob.glob(os.path.join(PARTS, "*.json"))):
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        print("[skip]", os.path.basename(path), e)
        continue
    if not isinstance(data, dict):
        continue
    for k, v in data.items():
        if not isinstance(k, str) or not isinstance(v, str):
            continue
        k, v = k.strip(), v.strip()
        if k and v and k != v and k not in merged:
            merged[k] = v

with open(TEMPLATE, "r", encoding="utf-8") as f:
    tpl = f.read()

# ensure_ascii=True -> all Chinese becomes \uXXXX -> zero encoding risk anywhere.
dict_json = json.dumps(merged, ensure_ascii=True, sort_keys=True, separators=(",", ":"))
engine = tpl.replace("__DICT__", dict_json)

with open(OUT_JS, "w", encoding="utf-8") as f:
    f.write(engine)

header = "\n".join([
    "// ==UserScript==",
    "// @name         Odysseus 中文汉化 (zh-CN)",
    "// @name:zh-CN   Odysseus 中文汉化",
    "// @namespace    " + GH,
    "// @version      " + VERSION,
    "// @description  把 Odysseus 自托管 AI 工作台界面汉化为简体中文（运行时覆盖层，不改源文件，可一键开关）",
    "// @description:zh-CN  把 Odysseus 界面汉化为简体中文，运行时覆盖、不改源文件、可一键开关",
    "// @author       xing0325",
    "// @match        http://localhost:7000/*",
    "// @match        http://127.0.0.1:7000/*",
    "// @match        http://localhost:7860/*",
    "// @match        http://127.0.0.1:7860/*",
    "// @run-at       document-start",
    "// @grant        none",
    "// @license      MIT",
    "// @homepageURL  " + GH,
    "// @supportURL   " + GH + "/issues",
    "// @downloadURL  https://raw.githubusercontent.com/xing0325/odysseus-zh-CN/main/odysseus-zh.user.js",
    "// @updateURL    https://raw.githubusercontent.com/xing0325/odysseus-zh-CN/main/odysseus-zh.user.js",
    "// ==/UserScript==",
    "",
])
with open(OUT_US, "w", encoding="utf-8") as f:
    f.write(header + engine)

print("entries        :", len(merged))
print("wrote zh-CN.js :", os.path.getsize(OUT_JS), "bytes")
print("wrote .user.js :", os.path.getsize(OUT_US), "bytes")
