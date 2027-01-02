# Organizationテンプレートの管理と初回適用

## 概要

Organization内で再利用できるテンプレートを使い、新しいCodebaseの初期ファイル構成を作成する。

## 利用条件

- テンプレートは[Organization](../0004_organization/organization-management.md)に紐づいている。
- テンプレートを利用するCodebaseは新規作成する。

## 機能仕様

- テンプレートは、Codebaseの初期構成に使うファイルおよびディレクトリの集合として扱う。
- Organization内でテンプレートを定義・管理できる。
- 同じOrganization内の複数のプロジェクトでテンプレートを再利用できる。
- 新しいCodebaseの作成時に、適用するテンプレートを複数指定できる。
- 各テンプレートの展開先ディレクトリを指定できる。
- 作成済みCodebaseは、適用元テンプレートの変更後も独立して管理する。

## 制約

- テンプレートの適用はCodebaseの作成時に行う。
- 既存Codebaseに対してテンプレートを再適用しない。
