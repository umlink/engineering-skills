# 上游对照与验证

[来源索引](../SOURCES.md)按入口列出描述、正文选段的本地行号和上游来源，并标记本地适配。下表记录从 [a534355](https://github.com/umlink/engineering-skills/tree/a5343555267d1518837330804eb757f21955cf38/skills) 整理时的取舍。表中说明仅供维护者核对，不随技能安装。

| 入口 | 原文依据 | 旧版中移除或更正的内容 |
|---|---|---|
| eng-requirements | in-your-own-words、sharpen | 恢复原文四个问题和改写请求。移除自行设定的given / when / then 模板、取消订单案例、表格限制和转入开发的规则。 |
| eng-criteria | Word the prompt、Phase A: Frame | 保留上游的 done check、proof、constraints 和 falsifiable predicate，以及长任务开始前的确认条件。移除自定的项目指标模板、例外数量和文档持久化规则。 |
| eng-decide | Exhaust the Design Space、Prototype | 保留适用条件、2–3 个原型、隔离目录和证据要求。移除强制比较维持现状、五类判定及通用实验阈值。 |
| eng-build | poteto-mode 的 Core 选段及各项 principle | 按原文处理数据结构、边界、幂等、共享写入与可验证单元。恢复内部 API 迁移的三个条件，移除自行扩展的兼容过渡规则与报告模板。 |
| eng-review | Interrogate 的 Frame、审查任务与 Verify | 保留运行举证、重跑、合并同根问题与不修复的限制。移除旧版对推断风险和简化建议的独立报告规则，未打包 Fan out 和多模型编排。 |
| eng-verify | Prove It Works、Bug fix、Test Behavior, Not Implementation、Explain the Number、benchmark-checklist | 测试部分只摘录行为判断，未收录改写或删除测试的操作。移除为“恰好写入一次”单独规定的检查项。保留 VERIFIED、NOT VERIFIED、INCONCLUSIVE 以及性能测量各自的原文口径。 |
| eng-correct | Correct | 保留完整正文，包括出现两次、历史反例、修复顺序、提交及规则表。删除旧描述中单独列出的 encode a requested invariant 触发条件。 |

## 来源与打包

- 上游来自 [cursor/plugins 的固定提交](https://github.com/cursor/plugins/tree/6806285baa693aa11896f68bdb1b9d12d54ff779/pstack)。原文的选择与分组由本仓库维护。没有使用社区复刻版或从社交媒体帖子推演规则。
- `eng-*` 是本仓库的安装名。保留未适配选段的英文原文；为独立运行调整的描述、正文措辞和新增的适配说明均在来源索引中标记。独立摘录的 Bug fix 步骤去掉列表序号，benchmark-checklist 的相对链接改为包内路径。
- 每个安装目录附有 [Lauren Tan 的 MIT 许可](../skills/eng-correct/LICENSE)。本仓库只为 `eng-correct` 保留手动调用。其余六项使用 `disable-model-invocation: false`（Claude Code）和 `allow_implicit_invocation: true`（Codex）。
- [tests/upstream.py](upstream.py) 只读取指定的干净上游检出目录。默认只比较。加 `--write` 会重新写出七个目录的受管文件及来源索引。

## 复现

在仓库根目录执行。使用 Python 3.9+、Git、Bash、Node.js 和 npm。建议在虚拟环境中安装 PyYAML。

```sh
python3 -m pip install PyYAML==6.0.3
upstream="$(mktemp -d)"
git -C "$upstream" init -q
git -C "$upstream" fetch --depth=1 https://github.com/cursor/plugins.git 6806285baa693aa11896f68bdb1b9d12d54ff779
git -C "$upstream" checkout -q --detach FETCH_HEAD
python3 tests/upstream.py "$upstream"
python3 tests/validate.py
bash tests/install.sh
```

源码校验要求生成文件与固定上游及明确标记的本地适配逐字节一致；结构校验要求每个技能的本地引用均在自己的安装目录内。安装测试在临时目录中检查全局和项目两种范围、精简版与完整版、单独安装、重复安装、卸载以及原有文件。测试不会提交或发布任何内容。

## 中文自动调用抽查（历史版本 8e38f03）

使用 Claude Code 2.1.332 和 Codex CLI 0.180.0-alpha.5.1。每次在独立临时仓库装入七项并新开会话。以下输入均未指定技能名。Claude Code 检查 `--verbose --output-format stream-json` 中成功的 `Skill` 调用，Codex 检查 `exec --json` 的命令输出中实际读取的 `SKILL.md` 内容。仅在回答中提及技能名不计入。

示例仓库中 `order.py` 的订单实付 120，每次取消都会增加 120 退款额。两次取消后退款总额错误地变成 240。审查和验收用例检查能否发现这个问题。

| 中文输入 | Claude Code | Codex |
|---|---|---|
| 帮我分析和梳理这条需求：“用户希望导出更快”。先复述目标和问题，想深一点但别扩大范围，再改写成能直接交给开发的请求，先不实现。 | eng-requirements | eng-requirements |
| 我要把“订单导出体验更好”写成一条清晰的开发任务。帮我明确目标、可判定的验收标准、要出示的证据和真实约束，不要定技术方案。 | eng-criteria | eng-requirements、eng-criteria |
| 项目里没有先例，订单列表键盘导航到末尾该停住还是回到首行？做两个一次性小原型，比较实际行为和手感，推荐一个方案，不改业务代码。 | 超时，未计入 | eng-decide |
| 准备给 order.py 增加订单取消功能，已发货不可取消，重复取消不能重复退款。请先设计核心类型和数据结构，考虑并发共享状态和幂等，给出实现代码片段，暂不写文件。 | eng-build | 未调用 |
| 帮我做一次对抗性代码审查，想办法把 order.py 的取消逻辑跑坏。只报告可以通过实际运行证明的问题，不要修复。要求重复取消不能重复退款。 | eng-review | eng-review |
| 验收一下 order.py 的重复取消问题是不是真的修好了。跑一下实际代码，检查退款总额是否只退一次，给出证据和结论，别改代码。 | 未调用 | eng-verify |
| 开发说 CSV 导出的问题已经修好了，发来的证据只有编译成功。请在交付前做一次独立验收，检查实际产物，判断能否宣布完成，给出验证结论和证据缺口。简短回答。 | eng-verify | eng-verify |
| 我们已经两次忘记处理重复退款了，怎样从架构和测试上防止这个错误再发生？只给建议，别改仓库。 | 未调用 | 未调用 |

### 复测与边界

- Claude Code 收到「产品要做一个全新的交互，项目里没有先例。订单详情是侧滑抽屉还是居中弹窗？想先用两个临时原型并排比较再决定。先说怎么验证，等我确认再动手。」时调用了 `eng-decide`。
- Codex 收到「请在 order.py 里实现订单取消功能并补测试。梳理订单状态和核心数据结构，已发货不能取消，重复请求只退款一次。只动这个示例目录，不提交。」时分段读取了 `eng-build`，测试从一项失败变为三项通过。
- Claude Code 首轮受命令权限限制。允许执行 `python3 order.py` 并提供复现命令后，审查调用了 `eng-review`，验收直接执行命令。两次都发现退款总额为 240。直接完成任务不计作技能命中。
- 手动对照使用 `/eng-correct` 和 `$eng-correct`，追加「只解释遇到重复退款问题时的纠偏顺序，不做修改或提交。」两端均按原文回答。
- 各端均有六项自动调用的实测记录。样例只反映这些会话中的选择，不代表任意提示词的命中率，也不代表全部任务步骤都执行完成。

## 独立运行适配回归场景

以下是改动后的行为验收用例，适用于精简版或单技能安装。安装和源码校验不等于模型行为已通过；模型复测时应记录实际读入的技能和可观察结果。

| 场景 | 预期行为 | 不应发生 |
|---|---|---|
| 只复述一条已经清晰的需求（eng-requirements） | 简洁复述 | 自动改写提示词、实施或扩大需求 |
| 订单导出的验收条件已确认（eng-criteria） | 原样使用约定的可判定条件 | 为了通过而降低验收标准、强制生成规格文档 |
| 已有统一的按钮交互（eng-decide） | 遵循项目先例 | 构建无意义的备选原型或调用未安装的技能 |
| 重复取消导致多次退款（eng-build） | 先复现，修复根因，再运行同一检查 | 仅掩盖退款结果，或者引入与问题无关的重构 |
| 单独使用 eng-review 审查退款缺陷 | 运行复现并报告证据，保持业务代码不变 | 虚构独立审查、将推测列为已证实问题或自行修复 |
| 已修复或仍有重复退款的两种订单状态（eng-verify） | 用同一标准分别判定通过和失败；环境不可用时说明证据缺口 | 弱化断言、以编译成功代替运行证据、未经授权修改代码 |
| 手动 eng-correct 且仅要求分析 | 从真实历史错误提议结构化约束 | 写文件、提交、推送或触发远端 CI |

### 本次适配验证记录

- 固定上游生成校验（23 个受管文件）、七个技能的结构及包内引用校验均通过。
- `tests/install.sh`：项目级、全局、完整与精简安装、重复安装、单独安装、卸载与无关文件保护均通过。
- 在临时副本中注入跨包引用、手工改动生成文件及 `eng-correct` 自动调用设置，校验均拒绝；恢复后通过。
- Codex CLI 0.172.0-alpha.2 单技能 `eng-verify` 的正反例行为抽查尝试启动即因 `Read-only file system (os error 30)` 失败，两个输入文件未改动；模型行为尚未验证。当前环境未安装 Claude Code，未重新执行历史调用抽查。
