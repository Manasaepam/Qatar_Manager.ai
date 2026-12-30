"""Read a CSV/Excel task list and map its columns to the report's fields."""
import re
from pathlib import Path

import pandas as pd

ALLOWED_EXTENSIONS = {".csv", ".xlsx", ".xlsm"}

# key, label, required, aliases (normalized: lowercase, single spaces)
FIELDS = [
    ("task", "Task / title", True,
     ["task", "task name", "title", "summary", "item", "work item", "name", "description"]),
    ("status", "Status", True, ["status", "state", "stage", "progress status"]),
    ("owner", "Owner", False,
     ["owner", "assignee", "assigned to", "responsible", "resource", "person", "team member"]),
    ("workstream", "Project / workstream", False,
     ["workstream", "project", "epic", "stream", "area", "component", "team", "category"]),
    ("priority", "Priority", False, ["priority", "severity", "importance"]),
    ("due", "Due date", False,
     ["due date", "due", "deadline", "target date", "end date", "finish date", "eta"]),
    ("progress", "% complete", False,
     ["% complete", "percent complete", "progress", "completion", "% done", "pct complete"]),
    ("notes", "Notes / risks", False,
     ["notes", "comments", "comment", "risk", "risks", "issues", "remarks", "blocker", "update"]),
]


def _norm(name):
    return re.sub(r"[\s_]+", " ", str(name)).strip().lower()


def read_table(path):
    """Return the first sheet / the CSV as a DataFrame with tidy column names."""
    path = Path(path)
    ext = path.suffix.lower()
    if ext == ".csv":
        try:
            df = pd.read_csv(path, encoding="utf-8-sig")
        except UnicodeDecodeError:
            df = pd.read_csv(path, encoding="latin-1")
    elif ext in (".xlsx", ".xlsm"):
        df = pd.read_excel(path, sheet_name=0)
    else:
        raise ValueError(f"Unsupported file type: {ext}")

    df.columns = [str(c).strip() for c in df.columns]
    df = df.loc[:, [c for c in df.columns if not c.startswith("Unnamed:")]]
    df = df.dropna(how="all")
    if df.empty:
        raise ValueError("The file has no data rows.")
    return df


def auto_map(columns):
    """Guess which column feeds each field: exact alias match first, then whole-word match."""
    normalized = {c: _norm(c) for c in columns}
    used, mapping = set(), {}

    def matches(name, alias, exact):
        if exact:
            return name == alias
        return re.search(rf"(?<!\w){re.escape(alias)}(?!\w)", name) is not None

    for exact in (True, False):
        for key, _label, _req, aliases in FIELDS:
            if key in mapping:
                continue
            for alias in aliases:
                hit = next(
                    (c for c, n in normalized.items()
                     if c not in used and matches(n, alias, exact)),
                    None,
                )
                if hit:
                    mapping[key] = hit
                    used.add(hit)
                    break
    return mapping


def validate_mapping(mapping, columns):
    errors = []
    for key, label, required, _aliases in FIELDS:
        col = mapping.get(key)
        if required and not col:
            errors.append(f"'{label}' is required.")
        elif col and col not in columns:
            errors.append(f"Column '{col}' for '{label}' is not in the file.")
    return errors
