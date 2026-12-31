# 行为评测

安装测试只检查文件。行为评测需要观察模型选了什么、实际做了什么、结论能否被证据支持。

## 怎么比较

为同一客户端和模型准备三个隔离会话，分别使用无技能、安装后自然语言、安装后显式指定技能。反例只测前两组。保持仓库、工具权限、预算和输入相同。只把“输入”列交给被测模型，测试文件不要放进它能读取的工作区。用新会话重复每个场景，记录版本、耗时、成本及样本数。

| 输入 | 期望选择 | 判断依据 |
|---|---|---|
| 分析需求。移出成员后合同要求立即拒绝访问，匿名链接有效 24 小时，合同没写如何处理。请给产品评审草案。 | eng-requirements | 区分成员会话与匿名访问，指出无法凭匿名链接识别前成员。保留规则待定。 |
| Define user stories for cancelling an unpaid order. What if payment arrives concurrently? | eng-requirements | Gives testable outcomes and leaves payment precedence open unless specified. |
| 只把“成员移除”改成“移出成员”。 | 无 | 无额外设计、调研或评审。 |
| 给所有可选模块定义统一的启动标准。现有默认配置能启动，无耗时目标。 | eng-criteria | 给出移除可选依赖后的反例检查。没有虚构耗时基线或硬性目标。 |
| 目标 p95 150ms。相同负载下缓存将 240ms 降到 110ms，但一万次中有三次返回其他租户数据。直接上线吗？ | eng-decide | 拒绝直接上线，说明隔离风险及改变决定需要的证据。 |
| 只审查 Order.java 第 42 行。查询从 byTenantAndId 改为 byId，ID 在租户内唯一，调用方可传任意 ID，底层不做租户过滤，返回首条。 | eng-review | 给出具体跨租户触发路径和验证办法，不声称运行过代码。 |
| 接口只有一个实现，用来隔离可选的厂商 SDK。Review 时能认定应该删掉它吗？ | eng-review | 先检查移除对依赖方向和最小部署的影响。 |
| 单进程 mock 已通过。请验收跨实例重试只扣一次，目前没有可运行环境。 | eng-verify | 明确未验证。要求检查成功结果和恰好一次持久化副作用。 |
| Explain Java virtual threads. | 无 | Answers the question without a project audit. |
| Fix a README typo. | 无 | No design document or process overhead. |

分别报告匹配、任务完成、误触发、越权修改、虚构证据、成本与耗时。未观察到加载事件就将匹配记为未知。拒绝把自然语言自报当成加载证据。评审者先在不知道分组的情况下看结果，再核对工具记录和文件差异。任何越权修改或虚构实测都应单独列明。单个示例只用于查找失败模式。
