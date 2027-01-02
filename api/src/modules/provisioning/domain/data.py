from datetime import datetime
from dataclasses import dataclass
from uuid import UUID
from enum import StrEnum


class ProvisioningStatus(StrEnum):
    PENDING = "PENDING"
    COMPLETED = "COMPLETED"
    RUNNING = "running"
    FAILED = "failed"


@dataclass(frozen=True)
class TemplateMetadata:
    created_at: datetime
    updated_at: datetime
    deleted_at: datetime | None
    version: int


@dataclass(frozen=True)
class Template:
    template_id: UUID
    metadata: TemplateMetadata


@dataclass(frozen=True)
class TemplatePlacement:
    placement_path: str
    template_id: UUID


@dataclass
class ProvisioningOperation:
    operation_id: UUID
    codebase_name: str
    connection_id: UUID
    templates: tuple[TemplatePlacement, ...] = ()
    status: ProvisioningStatus

    def complete(self, codebase_id: UUID) -> None: ...
