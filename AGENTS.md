# ドキュメント

ドキュメントが必要な場合は、`docs/README.md`を参照の上必要な情報だけを読み取る

# コマンド一覧

以下Shellを用意している。用途に応じて利用する。

- PRを作成する
`.codex/scripts/create-pr.sh`

- 未コミットのファイル一覧を取得する
`.codex/scripts/list-change-files.sh`


# ルール
- 開発時には最新の`origin/main`を起点とした`worktree`内で変更作業を実施する。

# 禁止事項
- 許可なく破壊的なGit操作を行うこと。
- 認証情報やシークレットをコミットすること。