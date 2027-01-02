# GitHub CLI 操作

対象の Project 番号、所有者、リポジトリ名は依頼ごとに確認する。以下のコマンドは構文例であり、取得結果を見てから個別に適用する。

```bash
gh project view 12 --owner OWNER --format json
# Project 全体を整理する場合、または重複・依存候補の特定に必要な場合のみ実行する
gh project item-list 12 --owner OWNER --limit 100 --format json
gh issue view NUMBER -R OWNER/REPO --json id,title,body,state,issueType,subIssues,blockedBy,blocking,projectItems
gh issue create -R OWNER/REPO --title '具体的な成果物' --body-file /path/to/body.md --type Task
gh project item-add 12 --owner OWNER --url https://github.com/OWNER/REPO/issues/NUMBER
gh issue edit NUMBER -R OWNER/REPO --add-blocked-by https://github.com/OWNER/OTHER-REPO/issues/PREREQUISITE
```

親子関係は `gh api graphql` の `addSubIssue` を使う。既存の親子関係を事前に確認し、同じ関係を二重に追加しない。親と子の node ID を取得してから実行する。

```bash
gh api graphql -f query='mutation($parent:ID!,$child:ID!){addSubIssue(input:{issueId:$parent,subIssueId:$child}){issue{id} subIssue{id}}}' -f parent=PARENT_NODE_ID -f child=CHILD_NODE_ID
```

`gh issue edit --add-blocked-by` は、依存される Issue に、先行 Issue の URL を渡す。Project の Relationships に現れる GitHub の Issue dependency を設定する。反映後に `blockedBy` と `blocking` を読み直す。

`gh issue create --type Task` が使えない環境では Issue を作成した後に `gh issue edit NUMBER --type Task` を使う。Project 名を推測して `--project` を指定せず、Project 番号と所有者を確認して `gh project item-add` で関連付ける。

本文の更新には `gh issue edit NUMBER --body-file` を使い、元の本文の意図と既存リンクを保つ。親の詳細が未確定であれば、仮説を事実として記載しない。操作後は対象 Issue の `projectItems` と親子・依存関係を再取得して確認する。Project 全体を変更した場合は一覧も再取得する。
