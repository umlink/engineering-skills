# Engineering Skills

Independent skills for Claude Code and Codex. The same Markdown files work in both clients. [中文](README.md) · [MIT](LICENSE)

## Install

Use Node.js, npm and Git. Choose the minimal or full set and one scope. Back up any local skills with matching names before installing. The [Skills CLI](https://github.com/vercel-labs/skills) version is pinned. The content follows the default branch.

### Minimal install · 3 skills

From your project root, run the following command. Replace `-p` with `-g` for a personal install.

```sh
npx --yes skills@1.13.1 add umlink/engineering-skills -p -a claude-code codex -s eng-criteria eng-decide eng-verify --copy -y --no-telemetry
```

Inspired by [Lauren Tan’s three capabilities](https://x.com/poteto/status/2137630422595231887), this selection combines design principles and project goals in `eng-criteria`. Use `eng-decide` to test a proposal cheaply and `eng-verify` to check the result against the original criteria. Keep agreed rules and metrics in existing project guidance. Each skill can run alone.

Selective installation leaves other skills in place. To switch from the full set, remove it at the same scope first.

### Full install · 7 skills

**Current project** — run from the project root.

```sh
npx --yes skills@1.13.1 add umlink/engineering-skills -p -a claude-code codex --copy -y --no-telemetry
```

**Personal** — available across projects.

```sh
npx --yes skills@1.13.1 add umlink/engineering-skills -g -a claude-code codex --copy -y --no-telemetry
```

The CLI copies files to `.claude/skills/` and `.agents/skills/` under the project or your home directory and manages lockfiles. It leaves project guidance and model settings alone. Keep just one agent name after `-a` for a single client. Add `-s eng-review` for a single skill. To install a reviewed revision, substitute its absolute checkout path for the repository name.

## Try a request

Start a fresh session. Describe your task or explicitly select a skill with `/eng-decide` in Claude Code or `$eng-decide` in Codex CLI or IDE. Automatic selection depends on the client and model.

| Skill | Example request | Look for |
|---|---|---|
| [eng-requirements](skills/eng-requirements/SKILL.md) | Define what order cancellation means. No edits. | A payment racing cancellation exposes a policy decision. |
| [eng-criteria](skills/eng-criteria/SKILL.md) | Specify what optional means for every adapter. | A negative test that boots without the vendor SDK. |
| [eng-decide](skills/eng-decide/SKILL.md) | Should we cache this query? | Evidence that could rule out the cache. |
| [eng-build](skills/eng-build/SKILL.md) | Implement settlement with retried payments. | Valid states and independently checked changes. |
| [eng-review](skills/eng-review/SKILL.md) | Review this tenant lookup diff. | A caller, a reachable failure and its code location. |
| [eng-verify](skills/eng-verify/SKILL.md) | Verify retries across two instances. | One durable effect and a successful response, or a clear gap. |
| [eng-correct](skills/eng-correct/SKILL.md) | We keep missing labels for new states. Prevent a recurrence. | A check that rejects the old mistake and accepts a valid change. |

Use the smallest skill that changes the outcome. Routine edits need none. These instructions do not grant tool permissions. Use eng-verify for a single defect and eng-correct for a recurring class of mistakes.

## Maintenance

Review local changes before rerunning the install command to update. For global removal add `-g` to this command.

```sh
npx --yes skills@1.13.1 remove eng-requirements eng-criteria eng-decide eng-build eng-review eng-verify eng-correct -a claude-code codex -y
```

Contributors can run the same checks as CI. Python and PyYAML are only needed for validation. Use a virtual environment.

```sh
python3 -m pip install PyYAML==6.0.3
python3 tests/validate.py
bash tests/install.sh
```

These check metadata, instruction presence, links, both guides, and installation and removal in isolated directories. Evaluate behavior separately with the [test cases](tests/scenarios.md). No claim of improved accuracy follows from successful installation.

Independently written, inspired by Lauren Tan's [pstack](https://github.com/cursor/plugins/tree/main/pstack) and [post on agent decisions](https://x.com/poteto/status/2137630422595231887). No affiliation. See the [Claude Code](https://code.claude.com/docs/en/skills) and [Codex](https://developers.openai.com/codex/skills) documentation.
