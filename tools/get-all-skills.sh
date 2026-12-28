#!/usr/bin/env bash
# Puts every skill on this computer. Skills that are already there are left alone.
#   bash tools/get-all-skills.sh              into ~/.claude/skills
#   bash tools/get-all-skills.sh DIR          into another skills folder
set -e
cd "$(dirname "$0")/.."
to="${1:-$HOME/.claude/skills}"
mkdir -p "$to"
new=0; there=0
add() { # folder, name
  if [ -e "$to/$2" ]; then there=$((there+1)); else cp -r "$1" "$to/$2"; new=$((new+1)); fi
}
for d in skills/*/ more-skills/*/; do add "${d%/}" "$(basename "$d")"; done
[ -e "$to/my-skill-gallery.html" ] || cp skills/my-skill-gallery.html "$to/"

# These two have no licence that allows a copy here, so they come from their makers, at the version that was checked.
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
get() { # name, repo, commit
  git init -q "$tmp/$1" && git -C "$tmp/$1" fetch -q --depth 1 "https://github.com/$2" "$3" && git -C "$tmp/$1" checkout -q FETCH_HEAD
}
if get remotion remotion-dev/skills 2d814248b8204fd4ee081ec67a8d334f020a3b88; then
  for d in "$tmp"/remotion/skills/*/; do add "${d%/}" "$(basename "$d")"; done
else echo "Could not get the Remotion skills. Run this again later."; fi
if get disk riza/ai-disk-cleanup bc5ae6efd9d7627fb612b2eb90b3a0660dd214a5; then
  mkdir "$tmp/disk-cleanup"
  { printf '%s\n' '---' 'name: disk-cleanup' 'description: Audit disk usage on this computer, report what is taking space in three risk tiers, and clean up only the items the user approves. Use when the user asks to free up disk space or find what is filling the disk.' 'disable-model-invocation: true' '---'
    sed '1,/^---$/d' "$tmp/disk/prompts/disk-cleanup.en.md"; } > "$tmp/disk-cleanup/SKILL.md"
  add "$tmp/disk-cleanup" disk-cleanup
else echo "Could not get disk-cleanup. Run this again later."; fi
echo "Added $new, already there $there. Skills in $to: $(ls "$to"/*/SKILL.md | wc -l)"
echo "Start a new Claude chat to use them."
