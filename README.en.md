# Engineering Skills

Five independent skills for Claude Code and Codex. The same Markdown files work in both clients. [中文](README.md) · [MIT](LICENSE)

## Install

Use Node.js, npm and Git. Choose one scope. Back up any local skills with matching names before installing. The [Skills CLI](https://github.com/vercel-labs/skills) version is pinned. The content follows the default branch.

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

Start a fresh session. Describe your task or explicitly select a skill with `/eng-requirements` in Claude Code or `$eng-requirements` in Codex CLI or IDE. Automatic selection depends on the client and model.

| Skill | Example request | Look for |
|---|---|---|
| [eng-requirements](skills/eng-requirements/SKILL.md) | Define what order cancellation means. No edits. | A payment racing cancellation exposes a policy decision. |
| [eng-criteria](skills/eng-criteria/SKILL.md) | Specify what optional means for every adapter. | A negative test that boots without the vendor SDK. |
| [eng-decide](skills/eng-decide/SKILL.md) | Should we cache this query? | Evidence that could rule out the cache. |
| [eng-review](skills/eng-review/SKILL.md) | Review this tenant lookup diff. | A caller, a reachable failure and its code location. |
| [eng-verify](skills/eng-verify/SKILL.md) | Verify retries across two instances. | One durable effect and a successful response, or a clear gap. |

Use the smallest skill that changes the outcome. Routine edits need none. These instructions do not grant tool permissions. Implementation stays with the host agent and the repository's own conventions.

## Maintenance

Review local changes before rerunning the install command to update. For global removal add `-g` to this command.

```sh
npx --yes skills@1.13.1 remove eng-requirements eng-criteria eng-decide eng-review eng-verify -a claude-code codex -y
```

Run `bash tests/install.sh` for isolated installation checks. Evaluate behavior separately with the [test cases](tests/scenarios.md). No claim of improved accuracy follows from successful installation.

Independently written, inspired by Lauren Tan's [pstack](https://github.com/cursor/plugins/tree/main/pstack) and [post on agent decisions](https://x.com/poteto/status/2137630422595231887). No affiliation. See the [Claude Code](https://code.claude.com/docs/en/skills) and [Codex](https://developers.openai.com/codex/skills) documentation.
