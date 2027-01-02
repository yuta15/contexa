# 概要
概要を知りたい場合は`README.md`を参照

# ルール

- ドキュメントは `docs/README.md` を起点に、必要な情報のみを参照する。
- 変更作業は最新の `origin/main` を起点とした Worktree 内で行う。
- 対応するカスタムエージェントが存在する作業は委譲する。
- メインエージェントは意思決定、作業調整、結果の統合を担当する。

# コマンド一覧

- PR作成: `.codex/scripts/create-pr.sh`
- 未コミットファイル一覧: `.codex/scripts/list-change-files.sh`

# 禁止事項

- 許可のない破壊的なGit操作。
- 認証情報やシークレットのコミット。