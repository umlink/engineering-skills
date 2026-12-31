# Engineering Skills

English excerpts from [Lauren Tan’s pstack 0.15.51](https://github.com/cursor/plugins/tree/6806285baa693aa11896f68bdb1b9d12d54ff779/pstack) for Claude Code and Codex. The seven `eng-*` names are local installation aliases. [Source map](SOURCES.md) distinguishes upstream excerpts from the local adaptations for standalone use.

[中文](README.md) · [Verification](tests/scenarios.md) · [Upstream MIT](skills/eng-correct/LICENSE) · [Repository MIT](LICENSE)

| Local alias | Upstream selection |
|---|---|
| [eng-requirements](skills/eng-requirements/SKILL.md) | in-your-own-words · sharpen |
| [eng-criteria](skills/eng-criteria/SKILL.md) | Word the prompt · Phase A: Frame |
| [eng-decide](skills/eng-decide/SKILL.md) | Exhaust the Design Space · Prototype |
| [eng-build](skills/eng-build/SKILL.md) | Core · Architect · Fix Root Causes · Model the Domain and related principles |
| [eng-review](skills/eng-review/SKILL.md) | Interrogate · in-your-own-words |
| [eng-verify](skills/eng-verify/SKILL.md) | Prove It Works · Test Behavior, Not Implementation · Explain the Number |
| [eng-correct](skills/eng-correct/SKILL.md) | Correct |

**Invocation** — Claude Code and Codex can select the first six skills automatically. You can also request them by name. Only `eng-correct` requires explicit invocation. Read `Correct` before use. It describes repository changes, one commit per mistake class, CI checks and a rule table in the agent instruction file. Explicit invocation does not expand the task’s authorization to edit, commit or push.

Each skill works independently. Local wording adaptations remove dependencies on unbundled workflows without adding fixed orchestration, model routing or mandatory multi-agent review. The minimal install selects three local aliases. This upstream revision has no skills named `design-principles`, `project-goals` or `empirical-research`.

## Install

Use Node.js, npm and Git. Choose one command. Back up local changes to skills with matching names.

**Minimal, current project** — switch `-p` to `-g` for personal use.

```sh
npx --yes skills@1.13.1 add umlink/engineering-skills -p -a claude-code codex -s eng-criteria eng-decide eng-verify --copy -y --no-telemetry
```

**Full, current project**

```sh
npx --yes skills@1.13.1 add umlink/engineering-skills -p -a claude-code codex --copy -y --no-telemetry
```

**Full, personal**

```sh
npx --yes skills@1.13.1 add umlink/engineering-skills -g -a claude-code codex --copy -y --no-telemetry
```

The [Skills CLI](https://github.com/vercel-labs/skills) copies files into `.claude/skills/` and `.agents/skills/` under the project or home directory and manages lockfiles. Keep one name after `-a` for a single client. Add `-s eng-review` to a full command for one skill. For a fixed revision, substitute its absolute checkout path for the repository name.

## Use

After installing or updating, open a fresh session and describe the task. For example, “The CSV export fix compiled. Check the actual output and decide whether we can call it done.” Skill selection depends on the model and prompt. To request a specific skill, both installation sets support these commands.

- Claude Code — `/eng-verify Check the CSV export fix and show the actual output.`
- Codex CLI or IDE — `$eng-verify Check the CSV export fix and show the actual output.`

With the full set, invoke `eng-correct` using `/eng-correct` in Claude Code or `$eng-correct` in Codex.

## Update and remove

Rerun the install command to update. Selective installation leaves other skills in place. Remove the previous set before switching scope or moving to the minimal set. Add `-g` for personal removal. For the minimal set keep only the three installed names.

```sh
npx --yes skills@1.13.1 remove eng-requirements eng-criteria eng-decide eng-build eng-review eng-verify eng-correct -a claude-code codex -y
```
