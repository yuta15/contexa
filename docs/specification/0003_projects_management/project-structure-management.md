# プロジェクト構成の管理

## 概要

Organization内のプロジェクトを、ComponentとCodebaseの関係で表現し、開発活動の変化に応じて構成を管理する。

## 利用条件

- 操作対象のプロジェクトはOrganizationに紐づいている。
- 操作主体には対象Organizationのリソースを管理する権限がある。

## 機能仕様

- Organizationは複数のProjectを保持できる。
- Projectは開発全体の管理単位、ComponentはProject内の論理的な単位、Codebaseは外部リポジトリと紐づくコード管理単位として扱う。
- Projectの構成としてComponentを追加、変更、削除できる。
- CodebaseをComponentに関連付け、関連付けを解除できる。
- Codebaseを現在のComponentから別のComponentへ再配置できる。再配置の前後でCodebaseと、それに紐づく外部リポジトリを維持する。
- 各Projectは、Codebaseとは独立した管理リポジトリを保持する。
- Project、Component、Codebaseのそれぞれに対応するコンテキストへアクセスできる。

## 制約

- 一つのCodebaseを複数のComponentまたはProjectに同時に所属させない。
- Codebaseの登録を解除しても、外部リポジトリを削除しない。
- Componentの分割方法に特定のアーキテクチャや技術構成を要求しない。

## 関連仕様

- [Organizationの管理](../0004_organization/organization-management.md)
- [GitHub連携とCodebaseの登録・作成](../0002_codebase_provisioning/github-codebase-management.md)

## 関連Issue

- [#7 プロジェクト構成と管理リポジトリの振る舞いを定義する](https://github.com/yuta15/contexa/issues/7)

## 関連コンセプト

- [プロジェクトの構成](../../concept/project-structure.md)
- [コンテキストの管理](../../concept/context-management.md)
