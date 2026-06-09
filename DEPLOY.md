# 从零部署 Odysseus + 中文汉化（小白照抄版）

> 目标：你只看了一篇小红书，也能把这套自托管 AI 工作台 **Odysseus** 装到自己电脑上，并且界面是中文的。
>
> 全程分三大步：**① 先把 Odysseus 装好并跑起来 → ② 套上中文汉化 → ③ 接一个大模型让它真正能用。**
> 看清自己是 **Windows** 还是 **Mac**，照对应那段抄即可。

---

## 准备工作（两个系统都要）

1. **装 Git**
   - Windows：去 https://git-scm.com/download/win 下载安装，一路下一步。
   - Mac：终端里输入 `git --version`，按提示装；或装 [Homebrew](https://brew.sh) 后 `brew install git`。
2. **装 Python 3.11 或更高**
   - Windows：去 https://www.python.org/downloads/ 下载，**安装时务必勾选 “Add Python to PATH”**。
   - Mac：`brew install python@3.11`，或官网下载。
3. 准备一个空文件夹放项目，比如 Windows 的 `C:\Users\你的用户名\`、Mac 的用户主目录。

---

## ① 装好并启动 Odysseus（最简路径）

### Windows（推荐用一键启动脚本）

打开 **PowerShell**（开始菜单搜 “PowerShell”，点开），逐条复制粘贴、每条按一次回车：

```powershell
git clone https://github.com/pewdiepie-archdaemon/odysseus.git
cd odysseus
powershell -ExecutionPolicy Bypass -File .\launch-windows.ps1
```

- 第 1 条：把项目下载到当前目录。
- 第 2 条：进入项目文件夹。
- 第 3 条：**一条命令搞定**——自动建虚拟环境、装依赖、初始化、启动服务（第一次会下载较多东西，耐心等几分钟）。这个脚本可反复运行，以后每次启动就跑这一条。

> 想手动也行：`py -3.11 -m venv venv` → `venv\Scripts\Activate.ps1` → `pip install -r requirements.txt` → `python setup.py` → `python -m uvicorn app:app --host 127.0.0.1 --port 7000`。

### Mac

打开 **终端**（Terminal），逐条粘贴回车：

```bash
git clone https://github.com/pewdiepie-archdaemon/odysseus.git
cd odysseus
./start-macos.sh
```

`start-macos.sh` 会自动装 Homebrew 依赖、建虚拟环境、初始化并启动。
**注意：Mac 启动后地址是 `http://127.0.0.1:7860`（不是 7000！因为 AirPlay 常占用 7000）。这个端口差异后面汉化时很关键。**

> 也可以用 Docker（Win/Mac 通用）：装好 Docker Desktop 后在项目里 `docker compose up -d --build`，地址 `http://localhost:7000`。但 Mac 上 Docker 用不了显卡，想本地跑模型还是建议上面的原生方式。

### 启动后必做：拿首次登录密码

- 启动时，**终端/PowerShell 窗口里会打印一行临时管理员密码**（账号默认是 `admin`）。
- 浏览器打开你的地址（Win：`http://localhost:7000`；Mac：`http://127.0.0.1:7860`），用 `admin` + 那个临时密码登录，进去后到 **Settings** 改成自己的密码。
- 找不到密码？回到那个一直开着的终端窗口往上翻；Docker 用户用 `docker compose logs odysseus` 查看。

> ⚠️ **启动脚本的窗口不要关**，关了服务就停了。下次用直接重跑启动那一条命令即可。

---

## ② 套上中文汉化

两种装法，**小白直接用「方法 A 油猴」最省事，不用碰文件、不用懂命令**。

### 方法 A：油猴脚本（推荐）

1. 浏览器装 **Tampermonkey（油猴）** 扩展：https://www.tampermonkey.net/ ，按浏览器选对应版本安装。
2. 点这个链接安装汉化脚本（**绝对地址，可直接抄**）：

   ```
   https://raw.githubusercontent.com/xing0325/odysseus-zh-CN/main/odysseus-zh.user.js
   ```

   油猴会弹出脚本安装页，点 **「安装 / Install」**。
   （如果没弹出：油猴图标 → 新建脚本 → 把上面链接的内容全选复制粘进去 → Ctrl+S 保存。）
3. 刷新你的 Odysseus 页面，界面自动变中文 🎉

> **Mac 用户 / 改过端口的用户 必看：**
> 这个脚本默认只对 `http://localhost:7000` 和 `http://127.0.0.1:7000` 生效。
> - **Mac 是 7860 端口，装完不会变中文！** 必须手动加一行：油猴图标 → 管理面板 → 点开「Odysseus 中文汉化」→ 找到一堆 `// @match` 那几行，照样子加一条：
>   ```
>   // @match http://127.0.0.1:7860/*
>   ```
>   保存后刷新。
> - 同理，你要是把端口换成别的（如 7001）或用局域网 IP 访问，也照葫芦画瓢加一条 `// @match http://你的地址:端口/*`。

### 方法 B：文件补丁（想让所有设备/手机访问都中文时用，需要会一点命令）

适合 Docker 部署、或想让别人电脑、手机访问这台 Odysseus 时也显示中文。

```bash
# 1) 先把汉化仓库下载下来
git clone https://github.com/xing0325/odysseus-zh-CN.git
cd odysseus-zh-CN

# 2) 指向你的 odysseus 文件夹运行（普通用户不用先 build，仓库里已带好 zh-CN.js）
python install.py C:\Users\你的用户名\odysseus      # Windows 示例
# 或 Mac/Linux：python install.py /路径/到/odysseus
```

刷新页面即可中文。**卸载：** `python uninstall.py 你的odysseus路径`。

> 这个脚本只是往 odysseus 的 `static/index.html` 注入一行加载语句，并拷入 `zh-CN.js`，**不改你的对话和数据**。

---

## ③ 接一个大模型，让它真正能用

Odysseus 刚装好是个「空壳」——没接模型时聊天不会有回复，别以为装坏了。最简单两条路二选一：

- **本地免费跑（推荐 Win 用户）：** 装 [Ollama](https://ollama.com/download)，装好后在 Odysseus 的 **Settings → 模型/Providers** 里添加接入点：
  ```
  http://localhost:11434/v1
  ```
  然后用 `ollama pull qwen2.5`（或别的模型）下个模型即可。
- **用云端 API：** 在 **Settings** 里填你的 OpenAI / OpenRouter 等 API Key，选个模型。

接好后回到聊天页，能正常对话 = 全部搞定。

---

## ④ 验证是否成功

- [ ] 浏览器打开地址（Win `localhost:7000` / Mac `127.0.0.1:7860`）能看到登录页。
- [ ] 用 `admin` + 终端里的临时密码登录成功。
- [ ] **界面是中文**（侧边栏、设置、聊天按钮等显示中文；没收录的少量词保持英文是正常的，不影响使用）。
- [ ] 在 Settings 接好模型后，聊天能收到 AI 回复。

四条都打勾，就部署成功了。

---

## ⑤ 常见坑（照这里排查）

| 现象 | 原因 / 解决 |
|---|---|
| **Mac 装了油猴脚本界面还是英文** | Mac 是 **7860** 端口，脚本默认只认 7000。按方法 A 里说的给脚本加 `// @match http://127.0.0.1:7860/*` 再刷新。 |
| **端口 7000 被占用 / 打不开** | 换端口：Docker 用户在 `.env` 设 `APP_PORT=7001` 重建；原生用户启动命令把 `--port 7000` 改成别的。**改了端口记得同步给油猴脚本加对应的 `@match` 行。** |
| **找不到首次登录密码** | 回到一直开着的启动终端窗口往上翻，那行临时密码就在里面；Docker 用 `docker compose logs odysseus`。 |
| **聊天没有任何回复** | 还没接模型。回到第 ③ 步装 Ollama 或填 API Key。 |
| **odysseus 更新（git pull）后界面又变英文了** | 只有「方法 B 文件补丁」会这样——注入行被更新覆盖了。重跑一次 `python install.py 你的路径` 即可恢复（油猴方法不受影响）。 |
| **想临时关掉中文 / 再打开** | 浏览器按 `F12` 打开控制台，粘贴运行：关闭 `localStorage.setItem('odysseusZh','off')`，重开 `localStorage.removeItem('odysseusZh')`，都需刷新生效。 |
| **克隆下来感觉不稳定/报错多** | odysseus 默认克隆的是 `dev` 开发分支，可能不稳。想要更稳：进 odysseus 目录跑 `git checkout main` 切到稳定分支后重新启动。 |
| **启动窗口一关服务就没了** | 正常现象。Odysseus 靠那个终端窗口在跑，别关；下次用重跑启动命令。 |

---

### 小结

1. 先装 Odysseus 本体（Win 跑 `launch-windows.ps1`，Mac 跑 `start-macos.sh`），到终端拿临时密码登录。
2. 装油猴 + 点一下汉化脚本链接（Mac 记得加 7860 的 `@match`）。
3. 在 Settings 接 Ollama 或 API，聊天能回复就大功告成。

不改源文件、随时一键开关、纯本地不联网——放心用。