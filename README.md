# Git 一次改动的旅程 · 代码动画（作业 B / C）

用一段 64 秒的代码动画讲清 Git 的四个位置（工作区、暂存区、本地仓库、远程仓库），
以及 `git branch` / `git checkout` / `git add` / `git commit` / `git reset` / `git merge`
执行前后到底变了什么。

同一个题目做了两版：**B 是初稿，C 是修改稿**。两版等长（64.0 s），改动集中在同一时间窗
（26.5–40.0 s 的 `git reset` 一章），可以直接逐帧并排对比。

> 提交清单（作业要求逐条对应到文件）：[`提交清单.md`](提交清单.md)

## 作品入口

| 版本 | 可独立播放的 HTML（推荐双击打开） | MP4 |
| --- | --- | --- |
| B 初稿 | [`B/index.html`](B/index.html) | [`dist/B.mp4`](dist/B.mp4) |
| C 修改稿 | [`C/index.html`](C/index.html) | [`dist/C.mp4`](dist/C.mp4) |

任务卡（作业 A）：[`TASK.md`](TASK.md)。制作过程与提示词：[`process.md`](process.md)。
设计规格：[`SPEC.md`](SPEC.md)。三条候选故事线：[`STORYLINES.md`](STORYLINES.md)。
自动检查记录：[`REVIEW.md`](REVIEW.md)。

## 打开方式

**看 HTML**：直接双击 `B/index.html`（或 `C/index.html`）。页面自带本地 GSAP、字体与音频，
断网也能播；**因为浏览器不允许带声音的页面自动播放，打开后点一下底部的「▶ 播放（含配音）」**，
之后空格键播放/暂停、`R` 重播，配音与垫乐会跟着时间轴一起走。

想让画面停在某一秒：在地址后加 `?t=31`（例如 `C/index.html?t=31`）即可跳到 31.0 s 并暂停，
用来对比两版同一个时间点（此模式下不自动播放声音）。

**看 MP4**：`dist/B.mp4`、`dist/C.mp4`，1920×1080、30 fps、64.0 s，**含配音与垫乐**（AAC 48 kHz 立体声）。

**改动画**：两个目录各自是一个 HyperFrames 工程。在该目录下执行
`npx hyperframes preview --background` 打开预览（HyperFrames 桌面版的 **Edit with Framey** 也能直接改），
`npx hyperframes check --json` 做契约检查，`npx hyperframes render --quality looks -o out.mp4` 出片。
`tools/make_c.py` 记录了 C 相对 B 的生成脚本（见 `process.md` §7）。

## 声音

- **配音**：中文男声，逐句生成（`tools/tts.ps1` + `tools/narration-*.json`），11 段，每段起点对齐章节，
  全部落在本章时间窗内。成品里人声段平均 −22 dB、纯垫乐段 −31 dB。
- **垫乐**：`tools/make_bgm.py` 用 numpy 合成的 64 秒环境垫（Am–F–C–G 四和弦铺底 + 低频持续音 +
  每 2 秒一次木质点击），音量压到人声的 1/6（`data-volume="0.16"`），不使用任何外部音乐素材。
- 两个音轨都是普通 `<audio>` 元素，带 `data-start`，由 HyperFrames 在渲染时混音；
  HTML 版在点击播放后由播放器按时间轴同步。

## 实际使用的 Skill

| Skill | 用在哪 |
| --- | --- |
| `hyperframes`（工作区内 `.dsh/skills/hyperframes/`） | 渲染契约、`SPEC.md` 的写法、镜头/动效/观感/审查方法；`references/format.md`、`motion.md`、`look.md`、`types/explainer.md`、`spec.md`、`story.md`、`review.md` 逐条对照过 |
| `hyperframes-cli`（工作区内 `.dsh/skills/hyperframes-cli/`） | `init` 建工程、`check --json` 做门禁、`snapshot --at` 看帧、`render --quality looks` 出片、`timeline`/`doctor` 排错 |

两个 Skill 的原文随仓库保留在 `.dsh/skills/` 下，便于核对我是按哪一版规则做的。

## 参考来源

1. 课程讲义《Git 与 GitHub · 版本管理与协作》（2026-11-27），第 7–19 页（四层存储载体、add/commit/reset 三种模式、
   branch/checkout/merge）、第 27–28 页（Vibe Coding 下的八个阶段）——四个位置的叫法、命令示例、
   `--soft / --mixed / --hard` 的语义都以讲义为准。
2. HyperFrames（heygen-com/hyperframes）：<https://github.com/heygen-com/hyperframes> —— 渲染契约、
   `data-start`/`data-duration` 时序模型、`check`/`snapshot`/`render` 工作流。
3. fy-code-animation：<https://github.com/Akillll-DuoHe/fy-code-animation> —— 中文任务卡与分镜的组织方式
   （`TASK.md` 先脚本后分镜、语义分镜而不是"一句一张卡"）。
4. Code Animation Prompts：<https://github.com/XiaoyeCodes/code-animation-prompts> —— 风格参考与
   "先选画风再写分镜"的取舍顺序；本片没有套用其中的具体风格编号。
5. Git 官方文档：<https://git-scm.com/docs/git-reset>、<https://git-scm.com/docs/git-merge> ——
   `reset` 三种模式对 HEAD / 索引 / 工作区的不同影响，`merge` 的合并点与两个父提交。
6. 项目内本地资源（来自课程起始工作区）：`assets/gsap.min.js`（GSAP 3）、`assets/fonts/Geist.woff2`；
   另引入 Noto Sans SC 500/700 与 JetBrains Mono 400/700 的 woff2（SIL OFL，随仓库分发，见 `assets/fonts/`）。

## 目录

```
git-animation/
├── TASK.md                 作业 A：任务卡（讲解脚本 + 分镜表 + 验收清单）
├── SPEC.md                 设计规格（把形容词换成数字）
├── STORYLINES.md           三条候选故事线与取舍理由
├── README.md               本文件
├── process.md              实际提示词、制作计划、设计判断、检查记录、B→C 对照
├── REVIEW.md               最后一次自检与遗留问题
├── assets/                 公共素材（GSAP、字体、音频源）
├── .dsh/skills/            hyperframes、hyperframes-cli 两个 Skill 的原文
├── B/                      初稿工程：index.html + assets/（含音频）+ hyperframes.json
├── C/                      修改稿工程：index.html + assets/（含音频）+ hyperframes.json
├── dist/                   B.mp4 / C.mp4（含音轨）
├── docs/                   草稿与关键帧（TASK-draft-v0.md、storyboard/ 分镜图）
└── tools/                  配音稿、TTS 脚本、垫乐生成、C 的生成脚本与各轮改写脚本
```

## 时间点对照（同一处修改）

| | B 初稿 | C 修改稿 |
| --- | --- | --- |
| `git reset` 一章 | 26.5–40.0 s | 26.5–40.0 s（同一时间窗） |
| 演示内容 | 只演示 `git reset --hard`，另两种模式用一行文字带过 | 依次演示 `--soft`（26.8 s）→ `--mixed`（31.3 s）→ `--hard`（35.6 s） |
| 卡片轨迹 | 仓库 → 消失 | 仓库 → 暂存区（--soft）→ 工作区（--mixed）→ 丢弃（--hard） |
| 这一章的配音 | 两句：`--hard` 是读档（27.0 s）、另两种模式只退回一部分（36.8 s） | 三句：soft（26.9 s）、mixed（31.6 s）、hard（35.9 s） |

改了什么、为什么改，见 `process.md` §7。
