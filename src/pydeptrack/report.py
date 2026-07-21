import json

from . import ProjectReport


def format_plain(report: ProjectReport) -> str:
    unused = report.candidate_unused
    lines = [f"packages={len(report.packages)}"]
    lines.append(f"import-top-levels={len(report.import_names)}")
    lines.append(f"used={len(report.used)}")
    lines.append(f"unused={len(unused)}")
    lines.extend(f"- {name}" for name in unused)
    return "\n".join(lines)


def format_json(report: ProjectReport) -> str:
    payload = {
        "root": str(report.root),
        "packages": report.packages,
        "used": report.used,
        "unused": list(report.candidate_unused),
    }
    return json.dumps(payload, indent=2)
