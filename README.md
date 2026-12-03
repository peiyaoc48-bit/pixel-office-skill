# 像素小办公室 · Pixel Office

一个 AI 技能（SKILL.md 格式）：把你同时开着的多个会话，画成一间像素风小办公室。支持 Claude Code、Cursor、Codex、Grok Build、WorkBuddy。
An agent skill (SKILL.md) that draws your parallel sessions as a little pixel-art office. Works with Claude Code, Cursor, Codex, Grok Build and WorkBuddy.

![示例效果 / Demo (fictional data)](docs/screenshot.png)

<sub>截图为虚构示例数据。 / The screenshot uses fictional sample data.</sub>

## 中文

### 能看到什么

- 墙上：倒计时、额度条、「等你 / 干活 / 休息」人数
- 办公室：每条工作线一个小人，按主题分区。打字 = 干活中，冒感叹号 = 等你回复，打盹 = 休息中
- 任务卡：每条线今天做什么、进度、卡点（点小人跳到对应卡片）
- 软木板完成墙：做完的事变成便利贴，可按线筛选

### 安装

需要 Python 3。会用 git 的话一行装完：

```bash
git clone https://github.com/peiyaoc48-bit/pixel-office-skill.git && python3 pixel-office-skill/install.py
```

不会的话，[下载 ZIP](https://github.com/peiyaoc48-bit/pixel-office-skill/archive/refs/heads/main.zip) 解压，然后三选一：

1. **双击安装**：Mac 双击 `install.command`，Windows 双击 `install.bat`。Mac 提示「无法验证开发者」时，到「系统设置 → 隐私与安全性」里点「仍要打开」。
2. **命令行**：`python3 install.py`（加 `--dry-run` 只看不装）
3. **让你的 AI 装**：对它说「按 AGENTS.md 安装 https://github.com/peiyaoc48-bit/pixel-office-skill」

安装脚本会自动识别你装了哪些工具：

| 工具 | 复制到 |
|---|---|
| Claude Code | `~/.claude/skills/` |
| Cursor、Codex、Grok Build | `~/.agents/skills/` |
| WorkBuddy | `~/.workbuddy/skills/`（也可以把 `pixel-office` 文件夹压缩后在技能管理里导入） |

其他工具用 `--dir 它的技能目录`。装完重启工具，说「帮我做个小办公室看板」，之后说「更新小办公室」。

**注意**：Claude 桌面应用里能自动读取会话和额度；其他工具读不到时，AI 会问你有哪些工作线。只能聊天、不能读写文件和运行命令的机器人用不了。

### 先看看效果

```bash
python3 pixel-office/scripts/build.py pixel-office/assets/data.example.json -o demo.html
```

```bash
open demo.html
```

### 可选功能

- 发布成私密网页
- 装成 Mac 桌面小组件（需要 [Übersicht](https://tracesof.net/uebersicht/)，AI 安装前会先问你）

### 隐私

生成的 `data.json` 和页面包含你的会话标题与任务内容，默认放在 `~/pixel-office/`。分享或提交代码前请确认没有带上它们。页面本身只从 Google Fonts 加载字体。

## English

### What you get

- Top wall: countdowns, usage bars, and how many workers are waiting / working / resting
- The office: one character per line of work, grouped into zones. Typing = working, "!" bubble = waiting for you, dozing = resting
- Task cards: next step, progress and blockers (click a character to jump to its card)
- Cork board: finished items become sticky notes, filterable by line

The page labels are currently **Chinese only**; your own data can be in any language.

### Install

Requires Python 3. With git, one line:

```bash
git clone https://github.com/peiyaoc48-bit/pixel-office-skill.git && python3 pixel-office-skill/install.py
```

Otherwise [download the ZIP](https://github.com/peiyaoc48-bit/pixel-office-skill/archive/refs/heads/main.zip), unzip, then pick one:

1. **Double-click** `install.command` (macOS; if blocked, allow it under System Settings → Privacy & Security) or `install.bat` (Windows)
2. **Command line:** `python3 install.py` (`--dry-run` to preview)
3. **Ask your AI:** "install https://github.com/peiyaoc48-bit/pixel-office-skill following its AGENTS.md"

The installer detects your tools: Claude Code → `~/.claude/skills/`; Cursor, Codex, Grok Build → `~/.agents/skills/`; WorkBuddy → `~/.workbuddy/skills/`. For anything else use `--dir`. Restart the tool and say "make me a pixel office dashboard".

Sessions and usage are collected automatically only in the Claude desktop app; elsewhere the AI uses what its platform offers or asks you. Chat-only bots that cannot touch files or run commands will not work.

### Try the demo

```bash
python3 pixel-office/scripts/build.py pixel-office/assets/data.example.json -o demo.html
```

```bash
open demo.html
```

### Optional extras

- Publish as a private web page
- Mac desktop widget via [Übersicht](https://tracesof.net/uebersicht/) (the AI asks before installing anything)

### Privacy

The generated `data.json` and page contain your session titles and tasks; they live in `~/pixel-office/` by default. Keep them out of anything you share or commit. The page itself only fetches fonts from Google Fonts.

## 目录 / Layout

```
pixel-office/
  SKILL.md                    AI 的操作步骤 / instructions for the agent
  assets/template.html        页面模板 / page template
  assets/data.example.json    示例数据 / sample data
  assets/ubersicht-widget.jsx 桌面小组件 / desktop widget
  scripts/build.py            data.json → index.html
install.py                    一键安装 / installer (.command, .bat 双击版)
AGENTS.md                     给 AI 的安装说明 / install notes for agents
```

## License

[MIT](LICENSE)
