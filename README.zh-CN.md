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
npx skills add ZhangPeibin/peibin-skills --skill tdd --skill handoff -a opencode -y
npx skills add ZhangPeibin/peibin-skills --all -a codex -a opencode -y
```

其他方式：

- **Claude Code**：通过 [`.claude-plugin/plugin.json`](./.claude-plugin/plugin.json) 把仓库作为插件加载。
- **Clone**：`git clone git@github.com:ZhangPeibin/peibin-skills.git`，再把需要的 Skill 软链接到 `~/.agents/skills` 或 `~/.cursor/skills`。

## 迁移到 SEK

本仓库保留可独立使用的技能。完整研发流程请参考 [SEK](https://github.com/ZhangPeibin/sek)。

- 用 `plan-it` 代替 `requirements-analysis`、`to-spec` 和 `to-tickets`。
- 用 `make-it` 执行已批准的 `plan-it` 计划，接替原来的 `implement`。
- 代码审查请使用 SEK 的 `code-review`。

## Skills

已归档的技能和旧流程图见 [archive](./archive/README.md)，插件不加载这些内容。

**工程实践**（`engineering/`）

- [to-commits](./skills/engineering/to-commits/) — 把未提交改动拆成聚焦的 Conventional Commits。
- [to-pr](./skills/engineering/to-pr/) — 根据已提交改动创建 Pull Request。
- [setup-engineering-workflow](./skills/engineering/setup-engineering-workflow/) — 根据仓库真实命令配置工作流和 AGENTS.md。
- [grilling](./skills/engineering/grilling/) — 一次一个问题地压力测试方案。
- [in-your-own-words](./skills/engineering/in-your-own-words/) — 用自己的话复述用户的目标和要解决的问题。
- [tdd](./skills/engineering/tdd/) — 用红绿重构循环做测试先行开发。
- [gh-fix-ci](./skills/engineering/gh-fix-ci/) — 排查失败的 GitHub Actions 检查。
- [handoff](./skills/engineering/handoff/) — 生成版本化交接物，让另一个会话接着做。

**工具**（`tools/`）

- [to-feature-doc](./skills/tools/to-feature-doc/) — 根据真实源码为现有功能写工程文档。
- [call-chain](./skills/tools/call-chain/) — 从入口到效果追踪调用链，每跳标 `file:line`。
- [diagram](./skills/tools/diagram/) — 按场景生成终端字符图、Markdown 中的 Mermaid 图或可编辑的 Excalidraw 流程图。
- [to-mermaid](./skills/tools/to-mermaid/) — 生成能在 Markdown 中稳定渲染的 Mermaid 图。
- [excalidraw-diagram](./skills/tools/excalidraw-diagram/) — 把架构、流程、状态机画成可编辑的 Excalidraw 文件。

**学习与讲解**（`learning/`）

- [teach](./skills/learning/teach/) — 用大白话把一个体系讲明白。

**移动端**（`mobile/`）

- [init-flutter-app](./skills/mobile/init-flutter-app/) — 从 `flutter-template` 初始化 Flutter 应用。
- [add-flutter-feature](./skills/mobile/add-flutter-feature/) — 给 `flutter-template` 项目增加分层 Feature。
- [android-app-monitor](./skills/mobile/android-app-monitor/) — 通过 ADB 采集 Android 内存、CPU、帧统计和日志。

## 来源

改编自其他项目的技能保留上游许可证，并在 `SOURCE.json` 里记录固定的 revision 和地址。每个技能的 `SKILL.md` 末尾都有 `Source` 段。

- [openai/skills](https://github.com/openai/skills) — `gh-fix-ci`（Apache-2.0）。
- [mattpocock/skills](https://github.com/mattpocock/skills) — `tdd`、`grilling`（MIT）。
- [cursor/plugins](https://github.com/cursor/plugins) — `in-your-own-words`、`teach`（整合了 `how` 和 `why` 的指引）（MIT）。

## 开发与验证

```bash
make check   # 仓库契约与 Skill 测试
make benchmark  # 离线校验评分器，详见 benchmarks/README.md
make audit   # 上下文窗口成本与重复文本
make lint    # 对脚本运行 Ruff
```

## License

[MIT](./LICENSE)
