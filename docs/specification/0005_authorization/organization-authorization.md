# Organization単位の認可

## 概要

Contexaのリソースに対する操作を、Organizationへの所属および付与された権限に基づいて制御する。

## 利用条件

- 操作主体はAuth0による認証を利用する。
- 操作対象のリソースはOrganizationに紐づいている。

## 機能仕様

- リソースへのアクセスおよび操作は、操作主体のOrganizationへの所属と、その主体に付与された権限に基づいて許可する。
- Ownerは自身が所属するOrganizationのリソースを管理できる。

## 制約

- 現行の対象では、各Organizationに単一のOwnerが所属する。
- Organizationをリソース管理および認可の単位とする。Organizationは[ユーザーの初回登録](../0001_user/user-registration.md)時に作成される。
