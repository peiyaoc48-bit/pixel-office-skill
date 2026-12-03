# 像素小办公室 · Pixel Office

一个 Claude Code skill：把你同时开着的多个会话，画成一间像素风小办公室。
A Claude Code skill that draws your many parallel sessions as a little pixel-art office.

![示例效果 / Demo (fictional data)](docs/screenshot.png)

<sub>截图为虚构示例数据。 / The screenshot uses fictional sample data.</sub>

## 中文

### 能看到什么

- 墙上：倒计时、额度条、「等你 / 干活 / 休息」人数
- 办公室：每条工作线一个小人，按主题分区。打字 = 干活中，冒感叹号 = 等你回复，打盹 = 休息中
- 任务卡：每条线今天做什么、进度、卡点（点小人跳到对应卡片）
- 软木板完成墙：做完的事变成便利贴，可按线筛选

### 安装

需要 Python 3。收集会话和额度用到 Claude 桌面应用（Code 标签页）自带的工具。

把本仓库下载到本地后，在仓库根目录执行：

```bash
mkdir -p ~/.claude/skills
```

```bash
cp -r pixel-office ~/.claude/skills/
```

新开一个会话，说「帮我做个小办公室看板」。之后说「更新小办公室」即可。

### 先看看效果

```bash
python3 pixel-office/scripts/build.py pixel-office/assets/data.example.json -o demo.html
```

```bash
open demo.html
```

### 可选功能

- 发布成私密网页
- 装成 Mac 桌面小组件（需要 [Übersicht](https://tracesof.net/uebersicht/)，Claude 安装前会先问你）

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

Requires Python 3. Collecting sessions and usage relies on tools built into the Claude desktop app (Code tab).

Download this repository, then from its root run:

```bash
mkdir -p ~/.claude/skills
```

```bash
cp -r pixel-office ~/.claude/skills/
```

Start a new session and say "make me a pixel office dashboard". Later, "update my pixel office".

### Try the demo

```bash
python3 pixel-office/scripts/build.py pixel-office/assets/data.example.json -o demo.html
```

```bash
open demo.html
```

### Optional extras

- Publish as a private web page
- Mac desktop widget via [Übersicht](https://tracesof.net/uebersicht/) (Claude asks before installing anything)

### Privacy

The generated `data.json` and page contain your session titles and tasks; they live in `~/pixel-office/` by default. Keep them out of anything you share or commit. The page itself only fetches fonts from Google Fonts.

## 目录 / Layout

```
pixel-office/
  SKILL.md                    Claude 的操作步骤 / instructions for Claude
  assets/template.html        页面模板 / page template
  assets/data.example.json    示例数据 / sample data
  assets/ubersicht-widget.jsx 桌面小组件 / desktop widget
  scripts/build.py            data.json → index.html
```
