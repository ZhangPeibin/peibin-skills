# peibin-skills

一套给 Codex、Claude Code 和 Cursor 使用的、可复用的 AI 编码 Agent Skills 与工程工作流。

[English](./README.md) | [简体中文](./README.zh-CN.md)

## 安装

用 skills CLI 安装整个 pack：

```bash
npx skills add ZhangPeibin/peibin-skills
```

只装部分 Skill 或指定 agent：

```bash
npx skills add ZhangPeibin/peibin-skills --list
npx skills add ZhangPeibin/peibin-skills --skill code-review --skill handoff -a opencode -y
npx skills add ZhangPeibin/peibin-skills --all -a codex -a opencode -y
```

其他方式：

- **Claude Code**：通过 [`.claude-plugin/plugin.json`](./.claude-plugin/plugin.json) 把仓库作为插件加载。
- **Clone**：`git clone git@github.com:ZhangPeibin/peibin-skills.git`，再把需要的 Skill 软链接到 `~/.agents/skills` 或 `~/.cursor/skills`。

## 工作流

按改动大小选最小的一条流程。

```mermaid
flowchart TB
  Q{"改动有多大？"}

  subgraph S["小改动 · 1–3 个文件，半天内"]
    direction LR
    S1("$tdd") --> S2("$code-review") --> S3("$to-commits") --> S4("$to-pr")
  end

  subgraph N["普通功能 · 多文件"]
    direction LR
    N1("$to-spec") --> N2("$to-tickets") --> N3("$implement") --> N4("$code-review") --> N5("$to-pr")
  end

  subgraph X["模糊或跨模块"]
    direction LR
    X1("$requirements-analysis") --> X2("$grilling") --> X3("$to-spec") --> X4("$to-tickets") --> X5("$implement") --> X6("$code-review") --> X7("$to-pr")
  end

  Q -->|"1–3 个文件，半天内"| S1
  Q -->|"多文件"| N1
  Q -->|"模糊或跨模块"| X1

  classDef plan fill:#dbeafe,stroke:#3b82f6,color:#1e3a8a
  classDef build fill:#dcfce7,stroke:#22c55e,color:#14532d
  classDef review fill:#fef3c7,stroke:#f59e0b,color:#78350f
  classDef ship fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
  classDef ask fill:#f8fafc,stroke:#334155,color:#0f172a

  class Q ask
  class X1,X2,X3,X4,N1,N2 plan
  class S1,N3,X5 build
  class S2,N4,X6 review
  class S3,S4,N5,X7 ship
```

**小改动**（1-3 个文件，半天内）

```text
$tdd → $code-review → $to-commits → $to-pr
```

跳过 spec 和 tickets。

**普通功能**（多文件，需要拆分）

```text
$to-spec → $to-tickets → $implement → $code-review → $to-pr
```

**模糊或跨模块的需求**

```text
$requirements-analysis → $grilling → $to-spec → $to-tickets → $implement → $code-review → $to-pr
```

需要 ADR 和术语表时，把 `$grilling` 换成 `$grill-with-docs`；跨多次会话时用 `$handoff`。

## Skills

**工程实践**（`engineering/`）

- [requirements-analysis](./skills/engineering/requirements-analysis/) — 逐项澄清需求，并持久保存讨论过程。
- [to-spec](./skills/engineering/to-spec/) — 把当前对话整理成 spec 并发布到 issue tracker。
- [in-your-own-words](./skills/engineering/in-your-own-words/) — 用自己的话复述目标与问题。
- [to-tickets](./skills/engineering/to-tickets/) — 把 spec 拆成带阻塞边的 tracer-bullet tickets。
- [implement](./skills/engineering/implement/) — 在配置好的 worktree 中实现 spec 或 ticket。
- [to-commits](./skills/engineering/to-commits/) — 把未提交改动拆成聚焦的 Conventional Commits。
- [to-pr](./skills/engineering/to-pr/) — 根据已提交改动创建 Pull Request。
- [setup-engineering-workflow](./skills/engineering/setup-engineering-workflow/) — 根据仓库真实命令配置工作流和 AGENTS.md。
- [grill-with-docs](./skills/engineering/grill-with-docs/) — 访谈式打磨设计，同时写 ADR 和术语表。
- [grilling](./skills/engineering/grilling/) — 一次一个问题地压力测试方案。
- [tdd](./skills/engineering/tdd/) — 用红绿重构循环做测试先行开发。
- [code-review](./skills/engineering/code-review/) — 审查指定范围的改动，只报告经过验证、有证据的缺陷。
- [gh-fix-ci](./skills/engineering/gh-fix-ci/) — 排查失败的 GitHub Actions 检查。
- [security-best-practices](./skills/engineering/security-best-practices/) — 语言和框架层面的安全审查。
- [handoff](./skills/engineering/handoff/) — 生成版本化交接物，让另一个会话接着做。

**工具**（`tools/`）

- [doc-it](./skills/tools/doc-it/) — 把会话结论写进 Markdown 或 README。长文可在授权后交给低成本模型，只传精简摘要。试试 `$doc-it 把刚才的方案写进项目文档`。
- [to-feature-doc](./skills/tools/to-feature-doc/) — 根据真实源码为现有功能写工程文档。
- [call-chain](./skills/tools/call-chain/) — 从入口到效果追踪调用链，每跳标 `file:line`。
- [to-mermaid](./skills/tools/to-mermaid/) — 生成能在 Markdown 中稳定渲染的 Mermaid 图。
- [excalidraw-diagram](./skills/tools/excalidraw-diagram/) — 把架构、流程、状态机画成可编辑的 Excalidraw 文件。
- [docx](./skills/tools/docx/) — 创建、读取、编辑 Word 文档。
- [pdf](./skills/tools/pdf/) — 读取、编辑、合并、拆分、填写 PDF。
- [webapp-testing](./skills/tools/webapp-testing/) — 用 Playwright 驱动和测试本地 Web 应用。
- [frontend-design](./skills/tools/frontend-design/) — 给 UI 一个明确的视觉方向。
- [skill-creator](./skills/tools/skill-creator/) — 创建、修改、评测和优化技能。
- [writing-great-skills](./skills/tools/writing-great-skills/) — 写出可预测技能的准则。
- [unslop](./skills/tools/unslop/) — 去掉文字里的 AI 腔和夸张。

**学习与讲解**（`learning/`）

- [how](./skills/learning/how/) — 讲清子系统怎么工作，代码该放哪里。
- [why](./skills/learning/why/) — 从记录里追溯设计动机和取舍。
- [teach](./skills/learning/teach/) — 用大白话把一个体系讲明白。

**移动端**（`mobile/`）

- [init-flutter-app](./skills/mobile/init-flutter-app/) — 从 `flutter-template` 初始化 Flutter 应用。
- [add-flutter-feature](./skills/mobile/add-flutter-feature/) — 给 `flutter-template` 项目增加分层 Feature。
- [android-app-monitor](./skills/mobile/android-app-monitor/) — 通过 ADB 采集 Android 内存、CPU、帧统计和日志。

## 来源

改编自其他项目的技能保留上游许可证，并在 `SOURCE.json` 里记录固定的 revision 和地址。每个技能的 `SKILL.md` 末尾都有 `Source` 段。

- [anthropics/skills](https://github.com/anthropics/skills) — `docx`、`pdf`、`skill-creator`、`webapp-testing`、`frontend-design`（Apache-2.0）。
- [openai/skills](https://github.com/openai/skills) — `gh-fix-ci`、`security-best-practices`（Apache-2.0）。
- [mattpocock/skills](https://github.com/mattpocock/skills) — `tdd`、`grilling`、`writing-great-skills`（MIT）。
- [cursor/plugins](https://github.com/cursor/plugins) — `how`、`why`、`teach`、`unslop`（MIT）。

## 开发与验证

```bash
make check   # 仓库契约与 Skill 测试
make audit   # 上下文窗口成本与重复文本
make lint    # 对脚本运行 Ruff
```

## License

[MIT](./LICENSE)
