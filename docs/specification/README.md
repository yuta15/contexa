# 仕様

システムが提供する機能および期待される振る舞いを定義する。

## 構成

| ディレクトリ | 管理対象 |
| --- | --- |
| [`0001_user/`](0001_user/README.md) | ユーザー |
| [`0002_codebase_provisioning/`](0002_codebase_provisioning/README.md) | コードベースの初期構築とプロビジョニング |
| [`0003_projects_management/`](0003_projects_management/README.md) | プロジェクト管理 |
| [`0004_organization/`](0004_organization/README.md) | 組織 |
| [`0005_authorization/`](0005_authorization/README.md) | 認可 |

各機能仕様の詳細は、配下のREADME.mdを参照する。

## 記述方針

- 外部から観測可能なシステムの振る舞いを記載する。
- 成立条件、操作および期待される結果を明確にする。
- 具体的な実現方式や実装詳細は記載しない。

## 管理方針

- 機能の責務と境界に応じて文書を分割・配置する。
- [仕様書テンプレート](templates.md)を使用する。
- ファイル名はケバブケースとする。
- 内容の重複を避け、関連文書は相対リンクで参照する。
- 現行仕様のみを管理する。
- 文書の追加・変更・削除に伴い、索引および参照リンクを更新する。
