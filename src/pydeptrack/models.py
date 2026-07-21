from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ImportInfo:
    module: str
    name: str | None = None
    lineno: int = 0
    col_offset: int = 0
    level: int = 0

    @property
    def top_level(self) -> str:
        return self.module.split(".")[0]

    @property
    def full_name(self) -> str:
        return f"{self.module}.{self.name}" if self.name else self.module


@dataclass(frozen=True)
class ModuleReport:
    path: Path
    imports: tuple[ImportInfo, ...] = ()
    has_init: bool = False


@dataclass
class ProjectReport:
    root: Path
    packages: tuple[str, ...]
    modules: tuple[ModuleReport, ...]
    import_names: tuple[str, ...]
    unused: tuple[str, ...] = ()

    @property
    def used(self) -> tuple[str, ...]:
        return tuple(sorted(set(self.packages) & set(self.import_names)))

    @property
    def candidate_unused(self) -> tuple[str, ...]:
        return tuple(sorted(set(self.packages) - set(self.import_names)))
