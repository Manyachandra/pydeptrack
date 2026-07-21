from __future__ import annotations

import ast
from collections.abc import Iterable, Sequence
from pathlib import Path

from .models import ImportInfo, ModuleReport, ProjectReport


def _iter_python_files(root: Path) -> Iterable[Path]:
    for path in sorted(root.rglob("*.py")):
        if any(part.startswith(".") for part in path.relative_to(root).parts):
            continue
        yield path


def _module_name(root: Path, path: Path) -> str | None:
    try:
        rel = path.relative_to(root)
        if rel.name == "__init__.py":
            return ".".join(rel.parts[:-1]) or None
        return ".".join(rel.parts[:-1] + (rel.name[:-3],)) or None
    except ValueError:
        return None


def _parse_imports(tree: ast.AST) -> Sequence[ImportInfo]:
    imports: list[ImportInfo] = []

    class Visitor(ast.NodeVisitor):
        def visit_Import(self, node: ast.Import) -> None:  # noqa: N802
            for alias in node.names:
                imports.append(ImportInfo(module=alias.name, lineno=node.lineno, col_offset=node.col_offset))
            self.generic_visit(node)

        def visit_ImportFrom(self, node: ast.ImportFrom) -> None:  # noqa: N802
            module = node.module or ""
            level = node.level or 0
            for alias in node.names:
                imports.append(ImportInfo(module=module, name=alias.name, lineno=node.lineno, col_offset=node.col_offset, level=level))
            self.generic_visit(node)

    Visitor().visit(tree)
    return imports


def scan(root: str | Path) -> ProjectReport:
    root = Path(root).resolve()
    packages: list[str] = []
    modules: list[ModuleReport] = []
    import_names: set[str] = set()

    for path in _iter_python_files(root):
        mod_name = _module_name(root, path)
        if mod_name is None:
            continue

        has_init = path.name == "__init__.py"
        if has_init:
            packages.append(mod_name)

        tree = ast.parse(path.read_text(encoding="utf-8"))
        imports = tuple(_parse_imports(tree))
        if imports:
            modules.append(ModuleReport(path=path, imports=imports, has_init=has_init))
            for item in imports:
                if item.level == 0:
                    import_names.add(item.top_level)

    return ProjectReport(
        root=root,
        packages=tuple(packages),
        modules=tuple(modules),
        import_names=tuple(sorted(import_names)),
    )
