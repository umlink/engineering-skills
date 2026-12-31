# Engineering Skills

为 Claude Code 和 Codex 整理的 [Lauren Tan · pstack 0.15.51](https://github.com/cursor/plugins/tree/6806285baa693aa11896f68bdb1b9d12d54ff779/pstack) 英文原文选段。保留本仓库的七个 `eng-*` 安装名。技能描述与正文可逐段对照[上游文件和行号](SOURCES.md)。

[English](README.en.md) · [变更对照与验证](tests/scenarios.md) · [上游 MIT](skills/eng-correct/LICENSE) · [本仓库 MIT](LICENSE)

## 选择入口

| 安装名 | pstack 原文 | 适用范围 |
|---|---|---|
| [eng-requirements](skills/eng-requirements/SKILL.md) | in-your-own-words · sharpen | 复述目标和问题，深化并改写请求 |
| [eng-criteria](skills/eng-criteria/SKILL.md) | Word the prompt · Phase A: Frame | 明确完成条件、证据、约束与范围 |
| [eng-decide](skills/eng-decide/SKILL.md) | Exhaust the Design Space · Prototype | 对没有先例的设计选择，用临时原型比较方案 |
| [eng-build](skills/eng-build/SKILL.md) | Core · Model the Domain · Boundary Discipline · Type System Discipline 等 | 数据建模、边界、幂等性、迁移和分步验证 |
| [eng-review](skills/eng-review/SKILL.md) | Interrogate · in-your-own-words | 运行并复核问题，只报告有运行证据的发现，不修复 |
| [eng-verify](skills/eng-verify/SKILL.md) | Prove It Works · Test Behavior, Not Implementation · Explain the Number | 核对真实产物，复验原始场景，检查测量数据 |
| [eng-correct](skills/eng-correct/SKILL.md) | Correct | 从真实重复错误出发，按原文顺序落实约束并回放 |

**调用方式**　前六个技能可由 Claude Code 和 Codex 按任务自动选择，也可手动指定。只有 `eng-correct` 需要手动调用。原文中的 `Correct` 包含修改代码、按错误类别提交、运行 CI 和维护指令文件中的规则表。调用前请确认任务范围。安装本身只复制文件并管理锁文件。

精简版由本仓库从七个入口中选出 `eng-criteria`、`eng-decide` 和 `eng-verify`。该版本的上游没有名为 `design-principles`、`project-goals`、`empirical-research` 的技能。选段保留上游对 `Feature`、`architect`、`arena` 和 `control` 等的引用，安装包不附带完整的 Cursor 工作流、模型调度或这些外部工具。

## 一键安装

需要 Node.js、npm 和 Git。在目标项目根目录选择一条命令。已有同名技能可能被覆盖，请先保留本地改动。

**精简版 · 当前项目**　如需全局安装，把 `-p` 换成 `-g`。

```sh
npx --yes skills@1.13.1 add umlink/engineering-skills -p -a claude-code codex -s eng-criteria eng-decide eng-verify --copy -y --no-telemetry
```

**完整版 · 当前项目**

```sh
npx --yes skills@1.13.1 add umlink/engineering-skills -p -a claude-code codex --copy -y --no-telemetry
```

**完整版 · 个人全局**

```sh
npx --yes skills@1.13.1 add umlink/engineering-skills -g -a claude-code codex --copy -y --no-telemetry
```

[Skills CLI](https://github.com/vercel-labs/skills) 将文件复制到项目根目录或主目录中的 `.claude/skills/` 和 `.agents/skills/`。只用一个客户端时，在 `-a` 后保留对应名称。只装一个技能时，在完整版命令中加 `-s eng-review`。如需复现特定版本，用已检出提交的本地绝对路径替换仓库名。

## 调用

安装或更新后重新打开会话，直接用中文描述任务即可。例如「开发说 CSV 导出的问题已经修好了，发来的证据只有编译成功。请在交付前做一次独立验收，检查实际产物，判断能否宣布完成。」模型会自行判断是否调用技能，不保证每次都选中同一个。

需要指定技能时，两个版本都支持以下写法。

- Claude Code　`/eng-verify 核对这次 CSV 导出修复，展示实际输出。`
- Codex CLI 或 IDE　`$eng-verify 核对这次 CSV 导出修复，展示实际输出。`

完整版中，手动调用 `eng-correct` 请使用 `/eng-correct`（Claude Code）或 `$eng-correct`（Codex）。

## 更新与移除

重跑原命令可更新所选技能。选择性安装不会移除其他技能。切换范围或从完整版切到精简版时，先移除原范围的安装。以下命令移除项目内的七个入口，全局移除加 `-g`。仅装精简版时只保留三个已安装的名称。

```sh
npx --yes skills@1.13.1 remove eng-requirements eng-criteria eng-decide eng-build eng-review eng-verify eng-correct -a claude-code codex -y
```
