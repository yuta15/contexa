"""
- ProjectはComponentを持たなくても存在できる。
- ComponentはCodebaseを持たなくても存在できる。
- Codebaseは複数のComponent・Projectに所属できない。
- Codebaseの登録解除によって外部リポジトリは削除されない。
- Connectionの変更によってCodebaseの識別子は変化しない。ただし、同じ外部リポジトリへの接続であることを確認する。
- 外部サービスの接続状態はProject Managementでは管理しない。
"""


from datetime import datetime
from dataclasses import dataclass, field
from uuid import UUID


@dataclass
class ProjectMetadata:
    created_at: datetime
    updated_at: datetime
    deleted_at: datetime | None = None


@dataclass
class CodebaseMetadata:
    created_at: datetime
    updated_at: datetime


@dataclass
class Codebase:
    codebase_id: UUID
    metadata: CodebaseMetadata
    codebase_name: str
    connection_id: UUID

    def change_connection(self, connection_id:UUID) -> None:...
    def change_codebase_name(self, codebase_name:str) -> None:...


@dataclass
class Component:
    component_id: UUID
    component_name: str
    codebases: list[UUID] = field(default_factory=list)
    labels: set[str] = field(default_factory=set)

    def register_codebase(self, codebase_id: UUID) -> None: ...
    def unregister_codebase(self, codebase_id: UUID) -> None: ...
    def change_component_name(self, name: str) -> None: ...
    def add_label(self, label: str) -> None: ...
    def remove_label(self, label: str) -> None: ...



@dataclass
class Project:
    project_id: UUID
    project_name: str
    metadata: ProjectMetadata
    components: list[Component] = field(default_factory=list)

    def add_component(self, component: Component) -> None: ...
    def remove_component(self, component_id: UUID) -> None: ...
    def change_project_name(self, name: str) -> None: ...