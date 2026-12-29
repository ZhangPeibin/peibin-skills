---
name: diagram
description: 绘制或解释架构、业务流程、调用时序、状态、依赖和数据流。CLI 默认直接显示 Unicode 字符图，文档使用 Mermaid，画板支持可编辑 Excalidraw。Use for terminal diagrams, Markdown diagrams and editable workflows.
---

# Diagram

当图能更清楚地表达关系时主动绘制。先提取参与者、方向、条件和结果，区别已确认与待定步骤。沿用用户语言与接口名。简单问题直接回答。

## 按交付目标选择

用户明确指定的格式优先。每个目标只加载需要的文件，路径相对本目录。

- CLI 或普通聊天解释 → [终端](references/terminal.md)。直接贴出 text 代码块，不要求用户运行渲染器。
- Markdown、README 或 Mermaid 源码 → [Mermaid](references/mermaid.md)。
- 复制到 Excalidraw 的业务流程 → [工作流](references/workflow.md) 和 Mermaid 规则。输出可粘贴代码。
- 可编辑画板或 .excalidraw 文件 → [画板](references/excalidraw.md)。使用 scripts/excalidraw.py 生成并检查。
- 跨角色业务流程同时参考工作流中的分支检查，输出格式仍按目标决定。

交付前从起点逐条核对方向、条件、异常和结束状态。多格式共用同一组事实。仅报告实际运行的验证。
