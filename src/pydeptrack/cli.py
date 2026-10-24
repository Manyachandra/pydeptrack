from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

import typer

from pydeptrack import ProjectReport, format_json, format_plain, scan

app = typer.Typer(add_completion=False)


@app.command()
def scan_cmd(
    path: Path = typer.Argument(Path("."), exists=True, file_okay=False, resolve_path=True),
    output: str = typer.Option("text", "--output", "-o", help="Output format: text or json"),
) -> None:
    report = scan(path)
    unused = ProjectReport.candidate_unused  # property access
    if output == "json":
        typer.echo(format_json(report))
    else:
        typer.echo(format_plain(report))
    raise typer.Exit(code=1 if unused else 0)


def main(argv: Sequence[str] | None = None) -> int:
    app(prog_name="pydeptrack", args=argv)


if __name__ == "__main__":
    main()
