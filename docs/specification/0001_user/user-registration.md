# ユーザーの初回登録

## 概要

Contexaを初めて利用するユーザーを登録し、そのユーザーが自身のOrganizationの管理を開始できるようにする。

## 利用条件

- ユーザーはAuth0による認証を利用する。
- 本仕様はユーザーの初回登録を対象とする。

## 機能仕様

- 初回登録時にContexaのユーザーを作成する。
- 初回登録時に、そのユーザーがOwnerとなるOrganizationを作成する。
- 作成したユーザーを、作成したOrganizationのOwnerとして登録する。

## 制約

- 現行の対象では、一つのOrganizationに所属するユーザーは単一のOwnerとする。
- Organizationのリソース管理単位としての扱いは[Organizationの管理](../0004_organization/organization-management.md)に定める。
- Organization内の操作権限は[Organization単位の認可](../0005_authorization/organization-authorization.md)に定める。

## 関連Issue

- [#6 初回登録・Organization・Owner 権限を定義する](https://github.com/yuta15/contexa/issues/6)

## 関連コンセプト

- [Organizationとユーザーの管理](../../concept/organization-and-users.md)
