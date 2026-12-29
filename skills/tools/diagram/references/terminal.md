# 终端图

使用等宽 text 代码块。默认 80 列，已知窗口更窄时调整 --width。先试运行再粘贴结果。以下命令在 Skill 根目录执行。

```sh
echo '{"type":"flow","items":["提交申请","Risk 复核","完成"]}' | python3 scripts/render_terminal.py
echo '{"type":"sequence","items":[["客户端","API","请求"],["API","客户端","回复"]]}' | python3 scripts/render_terminal.py
```

sequence 每行依次为发起者、接收者、动作，按时间从上往下。超宽会尝试将动作另起一行。flow 只接收线性步骤。

架构、依赖或分支用缩进树或箭头手排。树枝只表层级，方向用箭头。复杂图按阶段拆分并标注交接状态。例子：

```text
审批结果
├─ 通过 → 执行 → 对账
├─ 拒绝 → 关闭订单
└─ 超时 → 等待复核
```

把手排图正文通过 stdin 传给 python3 scripts/render_terminal.py --check。非零退出时缩短文字或拆图。检查器只检查宽度和控制字符。中文宽字符按两列，歧义字符按一列，组合音标不占列。避免 emoji、制表符与 ANSI 转义。遇到终端框线错位时用 ASCII 箭头和缩进。
