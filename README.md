# Odysseus 中文汉化 🇨🇳 (zh-CN overlay)

给 PewDiePie 开源的自托管 AI 工作台 **[Odysseus](https://github.com/pewdiepie-archdaemon/odysseus)** 套上中文界面。

运行时覆盖层 —— **不改 Odysseus 源文件、随时一键开关、Odysseus 更新了也不失效**。

- ✅ 覆盖 **2000+ 界面词条**（登录 / 侧边栏 / 聊天 / 设置 / Cookbook / 对比 / 文档 / 邮件 / 日历 / 记忆 / 技能 …）
- ✅ **只翻界面，绝不碰你的对话内容和 AI 输出**
- ✅ 两种装法：油猴脚本（小白一键）/ 文件补丁（服务器端永久）
- ✅ 没收录的词条保持英文 —— 只会“部分中文”，绝不会翻坏界面

> 没收录的英文留着也无所谓，欢迎提 issue / PR 补漏译。

> 🚀 **完全没装过 Odysseus？** 看 **[DEPLOY.md](DEPLOY.md)** —— 从零（装 Odysseus → 套上中文补丁）到真正能用的完整部署指南。

---

## 效果预览

> （这里贴汉化前后对比图：`docs/before.png` / `docs/after.png`）

---

## 方法一：油猴脚本（推荐，最省事）

适合：自己一个人用、不想动 Odysseus 文件、希望 Odysseus 更新后也不失效。

1. 浏览器装 **[Tampermonkey](https://www.tampermonkey.net/)**（油猴）扩展
2. 点这里安装脚本 👉 **[odysseus-zh.user.js](https://raw.githubusercontent.com/xing0325/odysseus-zh-CN/main/odysseus-zh.user.js)**
   （油猴会弹出安装页，点“安装”即可；或复制该文件 raw 链接，在油猴里“新建脚本”粘贴保存）
3. 打开 `http://localhost:7000` —— 界面自动变中文 🎉

> **端口/地址不是默认的？** 脚本已内置 `localhost:7000`（Windows/Linux 默认）和 `localhost:7860`（macOS 原生默认，AirPlay 常占 7000）。如果你的 Odysseus 在别的端口、或局域网 IP / Docker 上，在油猴里编辑本脚本，照着 `@match` 那几行加一条你的地址，例如：
> `// @match http://192.168.1.10:7000/*`

---

## 方法二：文件补丁（进阶 / 服务器端永久）

适合：想让**所有**访问这台 Odysseus 的浏览器都显示中文（包括手机、别人的电脑、Docker 部署）。

```bash
# 下载/克隆本仓库后，在仓库目录里运行，指向你的 Odysseus 路径：
python install.py /path/to/odysseus

# Windows 例：
python install.py C:\Users\you\odysseus

# 如果直接把本仓库放进了 odysseus 文件夹，也可以不带参数：
python install.py
```

刷新 `http://localhost:7000` 即可看到中文。

**卸载：** `python uninstall.py /path/to/odysseus`

> ⚠️ Odysseus 每次 `git pull` 更新后，注入的那行会被覆盖、界面变回英文 —— 重跑一次 `python install.py` 即可恢复。（`zh-CN.js` 本体是独立文件，不会冲突。）

---

## 一键开关

临时不想看中文？浏览器按 `F12` 打开控制台，运行：

```js
localStorage.setItem('odysseusZh', 'off')   // 关闭汉化，刷新生效
localStorage.removeItem('odysseusZh')        // 重新开启，刷新生效
```

---

## 原理

一个约 150KB 的纯前端脚本：

- 页面加载时扫描 DOM，把**精确命中词典**的英文文本换成中文；
- 用 `MutationObserver` 实时翻译 JS 动态生成的界面内容（Odysseus 大量界面是 JS 动态渲染的）；
- **整块跳过聊天记录 `#chat-history`、代码块、可编辑输入框** —— 所以你的对话和模型输出绝不会被翻译；
- 词典是「英文原文 → 中文」**精确匹配**，没收录的保持英文。

---

## 扩词 / 贡献

词典分片在 `src/zh-parts/*.json`（`{"English": "中文"}`）。改完在 `src/` 里重新生成产物：

```bash
cd src
python build.py     # 重新生成 ../zh-CN.js 和 ../odysseus-zh.user.js
```

欢迎 PR 补漏译、修不通顺的翻译。术语尽量沿用 `00_base.json` 里的统一译法。

---

## 隐私

纯前端、纯本地。**不联网、不收集任何数据**，只是在你自己的浏览器/机器上把界面英文显示成中文。

---

## 致谢 & 协议

- 汉化对象：[pewdiepie-archdaemon/odysseus](https://github.com/pewdiepie-archdaemon/odysseus)（MIT License）
- 本项目：**MIT License** —— 随便用、随便改、随便分享。

如果好用，给个 ⭐ Star 呗～
