#!/usr/bin/env bash

set -uo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
FAILED=0

update_repository() {
    local dir="$1"

    [[ -e "$dir/.git" ]] || return 0

    echo "Fetching: $dir"

    if ! git -C "$dir" fetch --prune origin \
        refs/heads/main:refs/remotes/origin/main; then
        echo "Failed to fetch: $dir" >&2
        FAILED=1
        return
    fi

    echo "Updated: $dir"
}

# ルートリポジトリ
update_repository "$ROOT_DIR"

# ルート直下のリポジトリ
for dir in "$ROOT_DIR"/*/; do
    [[ -d "$dir" ]] || continue
    update_repository "${dir%/}"
done

exit "$FAILED"