# Organizationの管理

## 概要

Organizationを、Contexa上のリソース管理および認可の単位として扱う。

## 利用条件

- Organizationはユーザーの初回登録時に作成される。
- 現行の対象では、一つのOrganizationに単一のOwnerが所属する。

## 機能仕様

- プロジェクト、テンプレート、外部サービスとの連携情報をOrganizationに紐づけて管理する。
- 同一Organizationに紐づくテンプレートおよび外部サービスとの連携は、そのOrganization内の複数のプロジェクトで利用できる。

## 制約

- 現行の対象では、一つのOrganizationに複数のユーザーを所属させる機能は含めない。
- Organization内のリソースに対する操作権限は[Organization単位の認可](../0005_authorization/organization-authorization.md)に従う。
- Organizationが保持するプロジェクトの構成は[プロジェクト構成の管理](../0003_projects_management/project-structure-management.md)に定める。

## 関連仕様

- [ユーザーの初回登録](../0001_user/user-registration.md)
- [Organization単位の認可](../0005_authorization/organization-authorization.md)
- [プロジェクト構成の管理](../0003_projects_management/project-structure-management.md)
- [Organizationテンプレートの管理と初回適用](../0002_codebase_provisioning/organization-templates.md)

## 関連Issue

- [#6 初回登録・Organization・Owner 権限を定義する](https://github.com/yuta15/contexa/issues/6)

## 関連コンセプト

- [Organizationとユーザーの管理](../../concept/organization-and-users.md)
