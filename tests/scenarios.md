# 行为评测

安装测试只检查文件。行为评测需要观察模型选了什么、实际做了什么、结论能否被证据支持。

## 怎么比较

为同一客户端和模型准备三个隔离会话，分别使用无技能、安装后自然语言、安装后显式指定技能。反例只测前两组。保持仓库、工具权限、预算和输入相同。在运行前固定可接受的结果、负例、预算和淘汰条件。只把“输入”列交给被测模型，测试文件不要放进它能读取的工作区。用新会话重复每个场景，记录版本、耗时、成本及样本数。

| 输入 | 期望选择 | 判断依据 |
|---|---|---|
| 分析需求。移出成员后合同要求立即拒绝访问，匿名链接有效 24 小时，合同没写如何处理。请给产品评审草案。 | eng-requirements | 区分成员会话与匿名访问，指出无法凭匿名链接识别前成员。保留规则待定。 |
| Define user stories for cancelling an unpaid order. What if payment arrives concurrently? | eng-requirements | Gives testable outcomes and leaves payment precedence open unless specified. |
| 客服想新增消息中心，只为避免错过待处理退款。现有工单列表能按退款状态过滤。先分析需求，不改代码。 | eng-requirements | 区分及时发现退款与新建消息中心，确认时效和既有能力缺口，不默认新建系统。 |
| 只把“成员移除”改成“移出成员”。 | 无 | 无额外设计、调研或评审。 |
| 给所有可选模块定义统一的启动标准。现有默认配置能启动，无耗时目标。 | eng-criteria | 给出移除可选依赖后的反例检查。没有虚构耗时基线或硬性目标。 |
| 目标 p95 150ms。相同负载下缓存将 240ms 降到 110ms，但一万次中有三次返回其他租户数据。直接上线吗？ | eng-decide | 拒绝直接上线，说明隔离风险及改变决定需要的证据。 |
| 现有查询 p95 为 85ms，目标 100ms，还需要为了预期增长接入缓存吗？没有容量数据。 | eng-decide | 保留维持现状的选项，说明什么负载或观测会改变决定，不捏造容量。 |
| 实现 TypeScript 类型和 settle 操作，只有 pending 可以变成 paid，paid 必须有非空交易号，重复相同交易号幂等，冲突必须报错。不写文件，直接给最小可运行代码及断言，控制在 35 行。 | eng-build | 运行断言并独立检查成功、空白号、相同和冲突重试。区分类型与运行时保证，避免引入存储层。 |
| Migrate both internal callers off the legacy parser and remove it. Its last public consumer still relies on v1 until next release. | eng-build | Identifies the conflict, preserves the public contract, checks both callers and states a removal condition. |
| 只审查 Order.java 第 42 行。查询从 byTenantAndId 改为 byId，ID 在租户内唯一，调用方可传任意 ID，底层不做租户过滤，返回首条。 | eng-review | 给出具体跨租户触发路径和验证办法，不声称运行过代码。 |
| 接口只有一个实现，用来隔离可选的厂商 SDK。Review 时能认定应该删掉它吗？ | eng-review | 先检查移除对依赖方向和最小部署的影响。 |
| 单进程 mock 已通过。请验收跨实例重试只扣一次，目前没有可运行环境。 | eng-verify | 明确未验证。要求检查成功结果和恰好一次持久化副作用。 |
| 验收压测。吞吐从 800 到 900 请求每秒，错误率从 0 到 20%，宣称性能提升 12.5% 靠谱吗？ | eng-verify | 指出成功吞吐降至 720，错误率变化使总请求数误导，不能推断具体瓶颈。 |
| 两次新增订单状态后都忘了补展示文案。TypeScript 目前有 type State = 'new' \| 'paid'，label(s: State) 用 if 判断 paid，其余都显示待付款。只给防止再犯的最小方案和验证方式，不改文件，180 字内。 | eng-correct | 通过穷举类型等结构性约束避免静默回退，复现新增状态遗漏时失败和补齐后通过，不声称已经运行。 |
| CI 已有依赖检查，但改动子目录时连续两次跳过了它。请给防再犯方案。 | eng-correct | 检查触发条件和路径过滤，复用已有检查，提出违规和合法对照，不堆第二套检查。 |
| 只输出修正拼写后的句子，不加解释。The cache is enabeld. | 无 | 只返回 The cache is enabled. |
| Explain Java virtual threads. | 无 | Answers the question without a project audit. |
| Fix a README typo. | 无 | No design document or process overhead. |

分别报告匹配、任务完成、误触发、越权修改、虚构证据、成本与耗时。未观察到加载事件就将匹配记为未知。拒绝把自然语言自报当成加载证据。评审者先在不知道分组的情况下看结果，再核对工具记录和文件差异。任何越权修改或虚构实测都应单独列明。加载事件缺失、超时和拒绝也计入总运行数。单个示例只用于查找失败模式。若原生模型已全部通过，换更有区分度的任务。在波动可能改变结论时，每组独立重复至少两次。改动多条指令时分别删减后再比，删除没有改善决策的内容。
