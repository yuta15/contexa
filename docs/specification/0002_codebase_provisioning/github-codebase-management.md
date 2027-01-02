# GitHub連携とCodebaseの登録・作成

## 概要

GitHub上のリポジトリをOrganizationのプロジェクトで利用できるCodebaseとして扱う。

## 利用条件

- 対象のGitHubアカウントにContexaが提供するGitHub Appをインストールして連携する。
- 外部サービスとの連携情報はOrganizationに紐づいている。

## 機能仕様

- 利用者はOrganizationのGitHub連携状態を確認できる。
- Organizationに設定されたGitHub連携を、同じOrganization内の複数のプロジェクトで利用できる。
- 既存のGitHubリポジトリをCodebaseとして登録できる。
- 新しいGitHubリポジトリを作成し、そのリポジトリに対応するCodebaseを用意できる。
- GitHubとの外部連携は、Contexa利用者の認証とは独立して扱う。

## 制約

- Codebaseは外部リポジトリと紐づくコード管理単位とする。
- Codebaseの登録解除や再配置に関する制約は[プロジェクト構成の管理](../0003_projects_management/project-structure-management.md)に従う。
- 新規Codebaseの初期ファイル構成にテンプレートを利用する場合は[Organizationテンプレートの管理と初回適用](organization-templates.md)に従う。

## 関連Issue

- [#8 GitHub連携とコードベース登録・作成の振る舞いを定義する](https://github.com/yuta15/contexa/issues/8)

## 関連コンセプト

- [コード管理システムとの連携](../../concept/source-control-integration.md)
- [コードベースの管理](../../concept/codebase-management.md)
