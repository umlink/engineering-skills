# Engineering Skills

Claude Code 和 Codex 共用的工程技能，覆盖需求分析、项目标准、技术决策、开发、审查、验收和持续纠错。

[English](README.en.md) · [评测用例](tests/scenarios.md) · [MIT](LICENSE)

> **用完整版试试需求分析**　“支持取消订单。先做需求分析，别改代码。”
>
> 一个有用的回答会指出，未付款订单可以怎样取消，支付回调和取消请求同时到达时哪条规则还没定。它会给出可测试的例子，把退款策略留给产品决策。

## 一键安装

准备好 Node.js、npm 和 Git。以下命令通过 [Vercel Skills CLI](https://github.com/vercel-labs/skills) 安装到两个客户端。选择精简版或完整版，再选一个范围。同名技能可能被覆盖，已有本地改动请先备份。命令固定了安装器版本，技能内容取自仓库默认分支。

### 精简安装 · 3 个技能

日常只需要定标准、选方案和验收结果时，在目标项目根目录执行。把 `-p` 换成 `-g` 即可全局安装。

```sh
npx --yes skills@1.13.1 add umlink/engineering-skills -p -a claude-code codex -s eng-criteria eng-decide eng-verify --copy -y --no-telemetry
```

这个组合借鉴 [Lauren Tan 的三个基础能力](https://x.com/poteto/status/2137630422595231887)，按实际任务划分入口。

| 技能 | 职责 | 用同一个问题试试 |
|---|---|---|
| `eng-criteria` | 确定设计取舍和项目目标 | 订单查询要加速，哪些正确性要求不能退让？ |
| `eng-decide` | 用最小实验检验提议 | 先看慢查询和执行计划，比较保持现状、加索引和加缓存。 |
| `eng-verify` | 根据已确认的标准验收 | 在相同负载下复测延迟和错误率，验证不同租户的同号订单不会串数据。 |

把确认过的取舍和指标保留在项目已有规范中，后续任务直接引用。实验结果与预期冲突时，先复核假设，保留原验收标准。无需固定按顺序调用。

选择性安装不会清除已装的其他技能。从完整版切换时，请先按下文卸载同一范围的整套技能。

### 完整安装 · 7 个技能

**当前项目**　推荐团队先在目标项目根目录运行。

```sh
npx --yes skills@1.13.1 add umlink/engineering-skills -p -a claude-code codex --copy -y --no-telemetry
```

**个人全局**　适合跨项目复用。

```sh
npx --yes skills@1.13.1 add umlink/engineering-skills -g -a claude-code codex --copy -y --no-telemetry
```

| 范围 | Claude Code | Codex |
|---|---|---|
| 项目 | `.claude/skills/` | `.agents/skills/` |
| 全局 | `~/.claude/skills/` | `~/.agents/skills/` |

安装器复制技能并管理锁文件。项目安装后检查 Git 差异，再决定是否提交给团队。不会给项目追加 `AGENTS.md`、`CLAUDE.md`、钩子或模型设置。只用一个客户端时，保留 `-a` 后对应的名字。只需要需求分析时加 `-s eng-requirements`。

## 用法

安装后重新打开会话。可以直接描述任务，让模型按描述匹配。需要确定选中哪一个时，在 Claude Code 中输入 `/eng-requirements`，在 Codex CLI 或 IDE 中输入 `$eng-requirements`，然后接上问题。不同客户端和模型的自动选择可能有差异。

| 你要解决的问题 | 技能 | 期望看到的结果 |
|---|---|---|
| 支持取消订单，哪些规则还没定？ | [eng-requirements](skills/eng-requirements/SKILL.md) | 角色、状态、业务边界、验收例子和待定选择 |
| 所有可选模块要遵循什么标准？ | [eng-criteria](skills/eng-criteria/SKILL.md) | 取舍规则、例外、能判失败的检查 |
| 查询变慢，值得加 Redis 吗？ | [eng-decide](skills/eng-decide/SKILL.md) | 同条件比较、决定性证据、改变建议的条件 |
| 实现订单支付，处理重复回调 | [eng-build](skills/eng-build/SKILL.md) | 合法状态、最小改动、可独立验证的实现 |
| 只审查这次订单查询改动 | [eng-review](skills/eng-review/SKILL.md) | 能触发的缺陷、代码位置、影响和验证方式 |
| 已修复重复扣款，跨实例重试真的安全吗？ | [eng-verify](skills/eng-verify/SKILL.md) | 实际观察、复现步骤、通过或失败及未验证项 |
| 新增状态时又漏了文案，如何防止再犯？ | [eng-correct](skills/eng-correct/SKILL.md) | 能拦住旧错误、放过合法改动的工程约束 |

每个技能都可独立使用。改文案、解释 API、实现清楚的小需求可以直接交给客户端。没有强制串行流程。需要多步工作时，把前一步确认的业务例子作为后续验证输入。只修一次故障时用 `eng-verify` 复现和验收。需要防止一类错误反复出现时用 `eng-correct`。

### 一个需求如何走到验收

1. **需求阶段**　要求“移出成员后立即禁止访问”。明确工作区权限与匿名分享链接是否受同一条规则约束。已有链接的处理方式尚未决定时，标为待定。
2. **决策阶段**　如果要求现有会话也立即失效，单靠令牌过期可能不满足要求。先查实际撤权路径，再比较备选方案。
3. **实施阶段**　让下载入口复用现有授权判断，先验证移出成员被拒绝，再检查其他成员的访问。
4. **审查阶段**　沿下载入口检查权限判断，找出绕过检查的真实调用路径。只报告有依据的风险。
5. **验收阶段**　用移除前取得的会话再次访问，检查已移除成员被拒绝，同时保留成员仍能下载。未决定的匿名链接策略单列。

## 更新与移除

检查本地修改后，重跑对应的安装命令即可更新。严格复现时检出已审核的提交，把安装命令里的仓库名换成该检出目录的绝对路径。不要同时在两个范围维护同名技能。

移除本项目安装的整套技能。移除全局版本时加 `-g`。

```sh
npx --yes skills@1.13.1 remove eng-requirements eng-criteria eng-decide eng-build eng-review eng-verify eng-correct -a claude-code codex -y
```

## 如何判断它有没有用

在本仓库运行下面的检查。Python 和 PyYAML 仅用于维护者校验，建议使用虚拟环境。

```sh
python3 -m pip install PyYAML==6.0.3
python3 tests/validate.py
bash tests/install.sh
```

`validate.py` 检查技能元数据、正文是否存在、本地链接、两份文档的技能列表和卸载命令。`install.sh` 使用隔离目录，检查两个版本的全局与项目安装、完整版重复安装、卸载残留、单技能选择和已有文件保留。两项均不调用模型。用[行为样例](tests/scenarios.md)独立比较原生模型、自动匹配和显式调用，确认实际收益。

## 设计来源

受 Lauren Tan 的 [pstack](https://github.com/cursor/plugins/tree/main/pstack) 和[项目原则、目标与实证研究](https://x.com/poteto/status/2137630422595231887)启发。这里的提示词独立编写，与原作者无隶属关系。采用两端共有的技能格式，不依赖特定模型、外部插件或额外授权。

[Claude Code 技能文档](https://code.claude.com/docs/en/skills) · [Codex 技能文档](https://developers.openai.com/codex/skills)
