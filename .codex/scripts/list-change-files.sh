#!/usr/bin/env bash

set -euo pipefail

BASE_REF="origin/main"
BASE_COMMIT="$(git merge-base "$BASE_REF" HEAD)"

{
    # コミット済み・ステージ済み・未ステージの変更
    git diff --name-only "$BASE_COMMIT"

    # 未追跡ファイル
    git ls-files --others --exclude-standard
} | sort -u