# peibin-skills

一套给 Codex、Claude Code 和 Cursor 使用的、可复用的 AI 编码 Agent Skills 与工程工作流。

[English](./README.md) | [简体中文](./README.zh-CN.md)

## 安装

```bash
git clone git@github.com:ZhangPeibin/peibin-skills.git
```

- **Claude Code**：通过 [`.claude-plugin/plugin.json`](./.claude-plugin/plugin.json) 把仓库作为插件加载。
- **Codex / Cursor**：把需要的 Skill 软链接到 `~/.agents/skills` 或 `~/.cursor/skills`。
- **单个 Skill**：`npx skills add ./skills/personal/<skill> --agent codex --copy -y`。

## 工作流

需求 → spec → ticket → 实现 → 提交 → Pull Request。

```text
$requirements-analysis → $to-spec → $in-your-own-words → $to-tickets → $implement → $to-commits → $to-pr
```

[![Skill 工作流](./docs/diagrams/skill-workflow.png)](./docs/diagrams/skill-workflow.excalidraw)

## Skills

**工作流**

- [requirements-analysis](./skills/personal/requirements-analysis/) — 逐项澄清需求，并持久保存讨论过程。
- [to-spec](./skills/personal/to-spec/) — 把当前对话整理成 spec 并发布到 issue tracker。
- [in-your-own-words](./skills/personal/in-your-own-words/) — 复述目标与问题，方便你确认 spec。
- [to-tickets](./skills/personal/to-tickets/) — 把 spec 拆成带阻塞边的 tracer-bullet tickets。
- [implement](./skills/personal/implement/) — 在配置好的 worktree 中实现 spec 或 ticket。
- [to-commits](./skills/personal/to-commits/) — 把未提交改动拆成聚焦的 Conventional Commits。
- [to-pr](./skills/personal/to-pr/) — 根据已提交改动创建 Pull Request。

**文档**

- [to-feature-doc](./skills/personal/to-feature-doc/) — 根据真实源码为现有功能写工程文档。
- [call-chain](./skills/personal/call-chain/) — 从入口到效果追踪调用链，每跳标 `file:line`。
- [to-mermaid](./skills/personal/to-mermaid/) — 生成能在 Markdown 中稳定渲染的 Mermaid 图。

**配置与审查**

- [setup-engineering-workflow](./skills/personal/setup-engineering-workflow/) — 根据仓库真实命令配置工作流和 AGENTS.md。
- [domain-modeling](./skills/personal/domain-modeling/) — 构建并打磨项目的领域模型。
- [grill-with-docs](./skills/personal/grill-with-docs/) — 访谈式打磨设计，同时写 ADR 和术语表。
- [code-review](./skills/personal/code-review/) — 审查指定改动，报告有证据的回归。
- [handoff](./skills/personal/handoff/) — 生成版本化交接物，让另一个会话接着做。

**移动端**

- [init-flutter-app](./skills/personal/mobile/init-flutter-app/) — 从 `flutter-template` 初始化 Flutter 应用。
- [add-flutter-feature](./skills/personal/mobile/add-flutter-feature/) — 给 `flutter-template` 项目增加分层 Feature。
- [android-app-monitor](./skills/personal/mobile/android-app-monitor/) — 通过 ADB 采集 Android 内存、CPU、帧统计和日志。

## Vendor Skills

- [mattpocock/skills](./skills/vendor/mattpocock/) — `tdd`、`writing-great-skills`、`grilling`。
- [pstack skills](./skills/vendor/poteto/) — `how`、`why`、`teach`、`unslop`。
- [Anthropic skills](./skills/vendor/anthropic/) — `skill-creator`、`pdf`、`docx`、`frontend-design`、`webapp-testing`。
- [OpenAI skills](./skills/vendor/openai/) — `openai-docs`、`gh-fix-ci`、`security-best-practices`。

每个集合都在本地 `SOURCE.json` 记录上游 revision，并保留上游许可证。

## 开发与验证

```bash
make check   # 仓库契约与 Skill 测试
make audit   # 上下文窗口成本与重复文本
make lint    # 对脚本运行 Ruff
```

## License

[MIT](./LICENSE)
