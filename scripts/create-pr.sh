#!/usr/bin/env bash

set -euo pipefail

if [[ $# -ne 2 ]]; then
    echo "Usage: $0 <title> <body-file>" >&2
    exit 1
fi

TITLE="$1"
BODY_FILE="$2"

if [[ ! -f "$BODY_FILE" ]]; then
    echo "PR body file not found: $BODY_FILE" >&2
    exit 1
fi

BRANCH="$(git branch --show-current)"

# mainおよびdetached HEADからのPR作成を禁止
if [[ -z "$BRANCH" || "$BRANCH" == "main" ]]; then
    echo "Invalid working branch: $BRANCH" >&2
    exit 1
fi

# 未コミットの変更がある場合は中断
if [[ -n "$(git status --porcelain)" ]]; then
    echo "Uncommitted changes exist." >&2
    exit 1
fi

# 最新のmainを取得
git fetch origin main >&2

# mainとの差分が存在することを確認
if [[ "$(git rev-list --count origin/main..HEAD)" -eq 0 ]]; then
    echo "No commits to submit." >&2
    exit 1
fi

# 作業ブランチをPush
git push -u origin "$BRANCH" >&2

# PRを作成
gh pr create \
    --base main \
    --head "$BRANCH" \
    --title "$TITLE" \
    --body-file "$BODY_FILE"