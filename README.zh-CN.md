# peibin-skills

一套给 Codex、Claude Code 和 Cursor 使用的、可复用的 AI 编码 Agent Skills 与工程工作流。

[English](./README.md) | [简体中文](./README.zh-CN.md)

## 安装

```bash
git clone git@github.com:ZhangPeibin/peibin-skills.git
```

- **Claude Code**：通过 [`.claude-plugin/plugin.json`](./.claude-plugin/plugin.json) 把仓库作为插件加载。
- **Codex / Cursor**：把需要的 Skill 软链接到 `~/.agents/skills` 或 `~/.cursor/skills`。
- **单个 Skill**：`npx skills add ./skills/<skill> --agent codex --copy -y`。

## 工作流

需求 → spec → ticket → 实现 → 提交 → Pull Request。

```text
$requirements-analysis → $to-spec → $in-your-own-words → $to-tickets → $implement → $to-commits → $to-pr
```

[![Skill 工作流](./docs/diagrams/skill-workflow.png)](./docs/diagrams/skill-workflow.excalidraw)

## Skills

**规划与交付**

- [requirements-analysis](./skills/requirements-analysis/) — 逐项澄清需求，并持久保存讨论过程。
- [to-spec](./skills/to-spec/) — 把当前对话整理成 spec 并发布到 issue tracker。
- [in-your-own-words](./skills/in-your-own-words/) — 复述目标与问题，方便你确认 spec。
- [to-tickets](./skills/to-tickets/) — 把 spec 拆成带阻塞边的 tracer-bullet tickets。
- [implement](./skills/implement/) — 在配置好的 worktree 中实现 spec 或 ticket。
- [to-commits](./skills/to-commits/) — 把未提交改动拆成聚焦的 Conventional Commits。
- [to-pr](./skills/to-pr/) — 根据已提交改动创建 Pull Request。

**审查与交接**

- [code-review](./skills/code-review/) — 审查指定改动，报告有证据的回归。
- [handoff](./skills/handoff/) — 生成版本化交接物，让另一个会话接着做。

**理解代码**

- [to-feature-doc](./skills/to-feature-doc/) — 根据真实源码为现有功能写工程文档。
- [call-chain](./skills/call-chain/) — 从入口到效果追踪调用链，每跳标 `file:line`。
- [to-mermaid](./skills/to-mermaid/) — 生成能在 Markdown 中稳定渲染的 Mermaid 图。

**设计与流程**

- [setup-engineering-workflow](./skills/setup-engineering-workflow/) — 根据仓库真实命令配置工作流和 AGENTS.md。
- [domain-modeling](./skills/domain-modeling/) — 构建并打磨项目的领域模型。
- [grill-with-docs](./skills/grill-with-docs/) — 访谈式打磨设计，同时写 ADR 和术语表。
- [grilling](./skills/grilling/) — 一次一个问题地压力测试方案。
- [tdd](./skills/tdd/) — 用红绿重构循环做测试先行开发。
- [writing-great-skills](./skills/writing-great-skills/) — 写出可预测技能的准则。

**讲解与写作**

- [how](./skills/how/) — 讲清子系统怎么工作，代码该放哪里。
- [why](./skills/why/) — 从记录里追溯设计动机和取舍。
- [teach](./skills/teach/) — 用大白话把一个体系讲明白。
- [unslop](./skills/unslop/) — 去掉文字里的 AI 腔和夸张。

**文档与 Web**

- [docx](./skills/docx/) — 创建、读取、编辑 Word 文档。
- [pdf](./skills/pdf/) — 读取、编辑、合并、拆分、填写 PDF。
- [skill-creator](./skills/skill-creator/) — 创建、修改、评测和优化技能。
- [webapp-testing](./skills/webapp-testing/) — 用 Playwright 驱动和测试本地 Web 应用。
- [frontend-design](./skills/frontend-design/) — 给 UI 一个明确的视觉方向。
- [openai-docs](./skills/openai-docs/) — 基于官方文档回答 OpenAI 和 Codex 问题。
- [gh-fix-ci](./skills/gh-fix-ci/) — 排查失败的 GitHub Actions 检查。
- [security-best-practices](./skills/security-best-practices/) — 语言和框架层面的安全审查。

**移动端**

- [init-flutter-app](./skills/mobile/init-flutter-app/) — 从 `flutter-template` 初始化 Flutter 应用。
- [add-flutter-feature](./skills/mobile/add-flutter-feature/) — 给 `flutter-template` 项目增加分层 Feature。
- [android-app-monitor](./skills/mobile/android-app-monitor/) — 通过 ADB 采集 Android 内存、CPU、帧统计和日志。

## 来源

改编自其他项目的技能保留上游许可证，并在 `SOURCE.json` 里记录固定的 revision 和地址。每个技能的 `SKILL.md` 末尾都有 `Source` 段。

- [anthropics/skills](https://github.com/anthropics/skills) — `docx`、`pdf`、`skill-creator`、`webapp-testing`、`frontend-design`（Apache-2.0）。
- [openai/skills](https://github.com/openai/skills) — `openai-docs`、`gh-fix-ci`、`security-best-practices`（Apache-2.0）。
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
