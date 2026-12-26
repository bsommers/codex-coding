#!/bin/sh
# Exercise installed commands away from the source tree and existing tools.
set -eu
repo=$(pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export UV_TOOL_DIR="$tmp/tools" UV_TOOL_BIN_DIR="$tmp/bin"
make install-uv
make install-system SUDO= PREFIX="$tmp/shared"
unset PYTHONPATH
cd "$tmp"
for bin in "$tmp/bin" "$tmp/shared/bin"; do
    (
        export PATH="$bin:$PATH"
        test "$(command -v codex-harness)" = "$bin/codex-harness"
        codex-harness init "$bin/demo" --profile advanced
        test -f "$bin/demo/.agents/skills/verification/SKILL.md"
        codex-harness prompt discovery
        codex-harness verify --project "$bin/demo"
    )
done
cd "$repo"
make install-system SUDO= PREFIX="$tmp/shared"
mkdir -p "$tmp/occupied/bin"
echo existing > "$tmp/occupied/bin/codex-harness"
touch "$tmp/codex_harness-test.whl"
if ./scripts/install-system.sh "$tmp/codex_harness-test.whl" "$tmp/occupied"; then
    exit 1
fi
test "$(cat "$tmp/occupied/bin/codex-harness")" = existing
