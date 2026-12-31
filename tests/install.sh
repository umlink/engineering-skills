#!/usr/bin/env bash
# Exercise the documented installer without writing to real user or project skill directories.
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd -P)"
source_dir="${1:-$root}"
sandbox="$(mktemp -d)"
trap 'rm -rf -- "$sandbox"' EXIT
export npm_config_cache="$(npm config get cache)"
export HOME="$sandbox/home" DISABLE_TELEMETRY=1
export CODEX_HOME="$HOME/.codex" CLAUDE_CONFIG_DIR="$HOME/.claude"
export XDG_CONFIG_HOME="$HOME/.config" XDG_STATE_HOME="$HOME/.local/state" XDG_CACHE_HOME="$HOME/.cache"
mkdir -p "$HOME" "$sandbox/demo project"
cd "$sandbox/demo project"
git init -q
names=(eng-requirements eng-criteria eng-decide eng-review eng-verify)
clients=(.agents .claude)
protected=(CLAUDE.md AGENTS.md .claude/CLAUDE.md .codex/AGENTS.md .agents/skills/other/SKILL.md .claude/skills/other/SKILL.md)
cli=(npx --yes skills@1.13.1)
for base in "$HOME" "$PWD"; do
  for file in "${protected[@]}"; do
    mkdir -p "$base/$(dirname "$file")"
    printf 'untouched\n' > "$base/$file"
  done
done

check_target() {
  local dest="$1" other="$2" client name
  for client in "${clients[@]}"; do
    for name in "${names[@]}"; do
      cmp "$root/skills/$name/SKILL.md" "$dest/$client/skills/$name/SKILL.md"
      test ! -e "$other/$client/skills/$name"
    done
  done
}

for scope in -p -g; do
  dest="$PWD"; other="$HOME"; remove=(remove)
  if [[ "$scope" == -g ]]; then
    dest="$HOME"; other="$PWD"; remove=(remove -g)
  fi
  for attempt in 1 2; do
    "${cli[@]}" add "$source_dir" "$scope" -a claude-code codex --copy -y --no-telemetry
    check_target "$dest" "$other"
  done
  "${cli[@]}" "${remove[@]}" "${names[@]}" -a claude-code codex -y
  for client in "${clients[@]}"; do
    for name in "${names[@]}"; do test ! -e "$dest/$client/skills/$name"; done
  done
  echo "PASS $scope install, repeat, isolation, removal"
done

"${cli[@]}" add "$source_dir" -p -a codex -s eng-review --copy -y --no-telemetry
cmp "$root/skills/eng-review/SKILL.md" .agents/skills/eng-review/SKILL.md
test ! -e .claude/skills/eng-review
test ! -e .agents/skills/eng-decide
for base in "$HOME" "$PWD"; do
  for file in "${protected[@]}"; do
    printf 'untouched\n' | cmp - "$base/$file"
  done
done
echo "PASS single skill, unrelated files"
