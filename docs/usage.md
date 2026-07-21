# pydeptrack usage

## Library usage

```python
from pathlib import Path
from pydeptrack import scan

report = scan(Path("/path/to/repo"))
print(report.used)
print(report.candidate_unused)
print(report.import_names)
```

## JSON output

```bash
pydeptrack /path/to/repo --output json
```

Example:

```text
{
  "root": "/path/to/repo",
  "packages": ["repo", "repo.utils"],
  "used": ["repo"],
  "unused": ["repo.utils"]
}
```
