#!/usr/bin/env bash
# 安装本分支提供的 skill：wpl-oml-standard
# 不需要任何“装哪个”的参数，分支决定内容；只可选择安装到哪个平台。
set -euo pipefail

SKILL_NAME="wpl-oml-standard"
DEFAULT_REF="skill/standard"
DEFAULT_SOURCE="wp-labs/wp-skills"

usage() {
  cat <<EOF
Usage: $0 [options]

安装 ${SKILL_NAME}（来自分支 ${DEFAULT_REF}）。

Options:
  --codex        安装到 ~/.codex/skills/
  --claude       安装到 ~/.claude/skills/
  --all          安装到所有已存在的平台目录（默认）
  --dir <path>   安装到自定义目录

Environment:
  WP_SKILLS_REF       覆盖要安装的分支或标签（默认 ${DEFAULT_REF}）
  WP_SKILLS_SOURCE    覆盖来源仓库（默认 ${DEFAULT_SOURCE}）
  WP_SKILLS_PLATFORM  codex | claude-code | auto
EOF
}

target_dirs=()
while [[ $# -gt 0 ]]; do
  case "$1" in
    -h|--help) usage; exit 0 ;;
    --codex) target_dirs+=("$HOME/.codex/skills"); shift ;;
    --claude) target_dirs+=("$HOME/.claude/skills"); shift ;;
    --all) shift ;;
    --dir)
      if [[ -z "${2:-}" ]]; then echo "Error: --dir requires a path argument" >&2; exit 2; fi
      target_dirs+=("$2"); shift 2 ;;
    *) echo "Error: Unknown argument $1" >&2; usage; exit 2 ;;
  esac
done

if [[ -n "${BASH_SOURCE[0]:-}" ]]; then
  repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
else
  repo_root=""
fi
src_dir=""
tmp_dir=""
cleanup() { [[ -n "$tmp_dir" && -d "$tmp_dir" ]] && rm -rf "$tmp_dir"; return 0; }
trap cleanup EXIT

if [[ ${#target_dirs[@]} -eq 0 ]]; then
  case "${WP_SKILLS_PLATFORM:-auto}" in
    codex) target_dirs+=("$HOME/.codex/skills") ;;
    claude-code) target_dirs+=("$HOME/.claude/skills") ;;
    *)
      [[ -d "$HOME/.codex/skills" ]] && target_dirs+=("$HOME/.codex/skills")
      [[ -d "$HOME/.claude/skills" ]] && target_dirs+=("$HOME/.claude/skills")
      [[ ${#target_dirs[@]} -eq 0 ]] && target_dirs+=("$HOME/.claude/skills")
      ;;
  esac
fi

if [[ -n "$repo_root" && -d "$repo_root/skills/$SKILL_NAME" ]]; then
  src_dir="$repo_root/skills/$SKILL_NAME"
else
  ref="${WP_SKILLS_REF:-$DEFAULT_REF}"
  source_repo="${WP_SKILLS_SOURCE:-$DEFAULT_SOURCE}"
  tmp_dir="$(mktemp -d "${TMPDIR:-/tmp}/wp-skills.XXXXXX")"
  echo "Cloning $source_repo (ref: $ref)..."
  if ! git clone --depth 1 --branch "$ref" "https://github.com/$source_repo.git" "$tmp_dir/repo" 2>/dev/null; then
    echo "Failed to clone $source_repo at ref $ref" >&2
    exit 1
  fi
  src_dir="$tmp_dir/repo/skills/$SKILL_NAME"
  if [[ ! -d "$src_dir" ]]; then
    echo "Skill not found in ref $ref: $SKILL_NAME" >&2
    exit 1
  fi
fi

echo ""
for target_base in "${target_dirs[@]}"; do
  dst_dir="$target_base/$SKILL_NAME"
  mkdir -p "$target_base"
  rm -rf "$dst_dir"
  cp -R "$src_dir" "$dst_dir"
  find "$dst_dir" -name '__pycache__' -type d -prune -exec rm -rf {} + 2>/dev/null || true
  find "$dst_dir" -name '.DS_Store' -type f -delete 2>/dev/null || true

  platform="custom"
  case "$target_base" in
    */.codex/skills) platform="codex" ;;
    */.claude/skills) platform="claude-code" ;;
  esac
  echo "Installed: $SKILL_NAME"
  echo "Platform:  $platform"
  echo "Location:  $dst_dir"
  echo ""
done
echo "Done."
