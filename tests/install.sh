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
names=()
for folder in "$root"/skills/*/; do
  test -f "${folder}SKILL.md"
  names+=("$(basename "$folder")")
done
clients=(.agents .claude)
protected=(CLAUDE.md AGENTS.md .claude/CLAUDE.md .codex/AGENTS.md .agents/skills/other/SKILL.md .claude/skills/other/SKILL.md)
cli=(npx --yes skills@1.13.1)
for base in "$HOME" "$PWD"; do
  for file in "${protected[@]}"; do
    mkdir -p "$base/$(dirname "$file")"
    printf 'untouched\n' > "$base/$file"
  done
done

# Check the whole installed set, including unexpected leftovers and dangling links.
check_set() {
  local base="$1" client="$2" entry
  shift 2
  local found=()
  for entry in "$base/$client/skills/"*; do
    [[ "${entry##*/}" == other ]] || found+=("${entry##*/}")
  done
  if [[ "${found[*]-}" != "$*" ]]; then
    echo "Unexpected skills under $base/$client: ${found[*]-} (expected $*)" >&2
    exit 1
  fi
}

check_target() {
  local dest="$1" other="$2" client name
  shift 2
  for client in "${clients[@]}"; do
    check_set "$dest" "$client" "$@"
    check_set "$other" "$client"
    for name in "$@"; do
      diff -r "$root/skills/$name" "$dest/$client/skills/$name"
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
    check_target "$dest" "$other" "${names[@]}"
  done
  "${cli[@]}" "${remove[@]}" "${names[@]}" -a claude-code codex -y
  check_target "$dest" "$other"
  core=(eng-criteria eng-decide eng-verify)
  "${cli[@]}" add "$source_dir" "$scope" -a claude-code codex -s "${core[@]}" --copy -y --no-telemetry
  check_target "$dest" "$other" "${core[@]}"
  "${cli[@]}" "${remove[@]}" "${core[@]}" -a claude-code codex -y
  check_target "$dest" "$other"
  echo "PASS $scope full and minimal install, repeat, isolation, removal"
done

"${cli[@]}" add "$source_dir" -p -a codex -s eng-review --copy -y --no-telemetry
cmp "$root/skills/eng-review/SKILL.md" .agents/skills/eng-review/SKILL.md
check_set "$PWD" .claude
check_set "$PWD" .agents eng-review
"${cli[@]}" remove eng-review -a codex -y
for base in "$HOME" "$PWD"; do
  for client in "${clients[@]}"; do check_set "$base" "$client"; done
  for file in "${protected[@]}"; do
    printf 'untouched\n' | cmp - "$base/$file"
  done
done
echo "PASS single skill, unrelated files"
