"""Turn a mapped task list into status-report metrics."""
import re
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta

import pandas as pd

STATUSES = ["Done", "In Progress", "On Hold", "Not Started", "Blocked", "Other"]

# Colors from the reference status palette; "In Progress" uses categorical slot 1
# and "Not Started"/"Other" use neutral ink so they never read as a status signal.
STATUS_COLORS = {
    "Done": "#0ca30c",
    "In Progress": "#2a78d6",
    "On Hold": "#fab219",
    "Not Started": "#c3c2b7",
    "Blocked": "#d03b3b",
    "Other": "#898781",
}
HEALTH_COLORS = {"Green": "#0ca30c", "Amber": "#fab219", "Red": "#d03b3b"}

_STATUS_WORDS = [
    ("Blocked", ["blocked", "blocker", "stuck", "impeded", "at risk", "escalated"]),
    ("On Hold", ["on hold", "hold", "paused", "deferred", "waiting", "postponed"]),
    ("Done", ["done", "complete", "completed", "closed", "resolved", "finished",
              "delivered", "released", "shipped", "accepted"]),
    ("In Progress", ["in progress", "progress", "wip", "doing", "active", "started",
                     "in review", "review", "testing", "qa", "in dev", "development",
                     "ongoing", "underway"]),
    ("Not Started", ["not started", "to do", "todo", "open", "new", "backlog",
                     "planned", "ready", "pending", "proposed"]),
]

_PRIORITY_RANK = [
    (0, ["critical", "blocker", "highest", "urgent", "p0", "p1 critical"]),
    (1, ["high", "major", "p1"]),
    (2, ["medium", "normal", "moderate", "p2"]),
    (3, ["low", "minor", "p3"]),
    (4, ["lowest", "trivial", "p4"]),
]

DUE_SOON_DAYS = 14


def normalize_status(raw):
    text = re.sub(r"[\s_\-]+", " ", str(raw)).strip().lower()
    if not text or text == "nan":
        return "Not Started"
    for status, words in _STATUS_WORDS:
        if text in words:
            return status
    # "not started", "not yet complete", ... would otherwise match the positive word.
    if re.match(r"not\b", text):
        return "Not Started"
    for status, words in _STATUS_WORDS:
        if any(re.search(rf"(?<!\w){re.escape(w)}(?!\w)", text) for w in words):
            return status
    return "Other"


def priority_rank(raw):
    text = str(raw).strip().lower()
    for rank, words in _PRIORITY_RANK:
        if text in words:
            return rank
    for rank, words in _PRIORITY_RANK:
        if any(w in text for w in words):
            return rank
    return 5


def _parse_progress(series):
    def one(v):
        if pd.isna(v):
            return None
        s = str(v).strip().rstrip("%").strip()
        try:
            return float(s)
        except ValueError:
            return None

    values = series.map(one)
    numeric = values.dropna()
    # A column of fractions (0-1) is scaled to percent.
    if not numeric.empty and numeric.max() <= 1:
        values = values.map(lambda x: None if x is None else x * 100)
    return values.map(lambda x: None if x is None else max(0.0, min(100.0, x)))


def _parse_dates(series, dayfirst):
    return pd.to_datetime(series, errors="coerce", dayfirst=dayfirst, format="mixed").dt.date


def _clean_text(series):
    return series.map(lambda v: "" if pd.isna(v) else str(v).strip())


@dataclass
class Report:
    title: str
    period: str
    as_of: date
    generated_at: datetime
    tasks: pd.DataFrame
    has: dict
    kpis: dict
    health: str
    health_reason: str
    status_counts: list
    by_owner: pd.DataFrame | None
    by_workstream: pd.DataFrame | None
    by_priority: list
    overdue: pd.DataFrame
    blocked: pd.DataFrame
    upcoming: pd.DataFrame
    highlights: list = field(default_factory=list)


def _breakdown(tasks, column):
    """Rows = values of `column`, columns = statuses present + Overdue + Total."""
    present = [s for s in STATUSES if (tasks["status"] == s).any()]
    table = (
        tasks.assign(key=tasks[column].replace("", "Unassigned"))
        .pivot_table(index="key", columns="status", values="task", aggfunc="count", fill_value=0)
        .reindex(columns=present, fill_value=0)
    )
    table["Overdue"] = tasks.assign(key=tasks[column].replace("", "Unassigned")).groupby("key")["overdue"].sum()
    table["Total"] = table[present].sum(axis=1)
    table = table.fillna(0).astype(int).sort_values(["Total", "Overdue"], ascending=False)
    table.index.name = None
    return table


def build_report(df, mapping, *, title, period="", as_of=None, dayfirst=False):
    as_of = as_of or date.today()
    has = {key: bool(mapping.get(key)) for key in
           ("owner", "workstream", "priority", "due", "progress", "notes")}

    tasks = pd.DataFrame({"task": _clean_text(df[mapping["task"]])})
    tasks["status_raw"] = _clean_text(df[mapping["status"]])
    tasks["status"] = tasks["status_raw"].map(normalize_status)
    for key in ("owner", "workstream", "priority", "notes"):
        tasks[key] = _clean_text(df[mapping[key]]) if has[key] else ""
    tasks["due"] = _parse_dates(df[mapping["due"]], dayfirst) if has["due"] else None
    tasks["progress"] = _parse_progress(df[mapping["progress"]]) if has["progress"] else None
    tasks.loc[tasks["status"] == "Done", "progress"] = 100.0 if has["progress"] else None
    tasks = tasks[tasks["task"] != ""].reset_index(drop=True)

    open_mask = tasks["status"] != "Done"
    due = tasks["due"]
    has_due = due.notna() if has["due"] else pd.Series(False, index=tasks.index)
    tasks["days_overdue"] = [
        (as_of - d).days if ok and d < as_of and is_open else 0
        for d, ok, is_open in zip(due, has_due, open_mask)
    ]
    tasks["overdue"] = tasks["days_overdue"] > 0

    total = len(tasks)
    counts = tasks["status"].value_counts()
    count = lambda s: int(counts.get(s, 0))  # noqa: E731
    soon_limit = as_of + timedelta(days=DUE_SOON_DAYS)
    upcoming_mask = open_mask & has_due & tasks["due"].map(
        lambda d: d is not None and not pd.isna(d) and as_of <= d <= soon_limit)

    kpis = {
        "total": total,
        "done": count("Done"),
        "in_progress": count("In Progress"),
        "not_started": count("Not Started"),
        "on_hold": count("On Hold"),
        "blocked": count("Blocked"),
        "overdue": int(tasks["overdue"].sum()),
        "due_soon": int(upcoming_mask.sum()),
        "completion_pct": round(100 * count("Done") / total) if total else 0,
        "avg_progress": (round(tasks["progress"].dropna().mean())
                         if has["progress"] and tasks["progress"].notna().any() else None),
    }

    health, reason = _health(kpis)

    def sort_cols(frame, by, ascending):
        return frame.sort_values(by, ascending=ascending).reset_index(drop=True)

    overdue = sort_cols(tasks[tasks["overdue"]], "days_overdue", False)
    blocked = tasks[tasks["status"] == "Blocked"].reset_index(drop=True)
    upcoming = sort_cols(tasks[upcoming_mask], "due", True)

    by_priority = []
    if has["priority"]:
        pr = tasks[tasks["priority"] != ""].groupby("priority").agg(
            total=("task", "count"),
            open=("status", lambda s: int((s != "Done").sum())),
            overdue=("overdue", "sum"),
        )
        by_priority = sorted(
            ((name, int(r.total), int(r.open), int(r.overdue)) for name, r in pr.iterrows()),
            key=lambda row: (priority_rank(row[0]), row[0]),
        )

    report = Report(
        title=title or "Project Status Report",
        period=period,
        as_of=as_of,
        generated_at=datetime.now(),
        tasks=tasks,
        has=has,
        kpis=kpis,
        health=health,
        health_reason=reason,
        status_counts=[(s, count(s)) for s in STATUSES if count(s)],
        by_owner=_breakdown(tasks, "owner") if has["owner"] else None,
        by_workstream=_breakdown(tasks, "workstream") if has["workstream"] else None,
        by_priority=by_priority,
        overdue=overdue,
        blocked=blocked,
        upcoming=upcoming,
    )
    report.highlights = _highlights(report)
    return report


def _health(k):
    """Red: >=10% blocked or >=20% overdue. Amber: anything blocked or >=5% overdue."""
    total = k["total"] or 1
    blocked_pct, overdue_pct = k["blocked"] / total, k["overdue"] / total
    if blocked_pct >= 0.10 or overdue_pct >= 0.20:
        return "Red", f"{k['blocked']} blocked and {k['overdue']} overdue of {k['total']} tasks"
    if k["blocked"] or overdue_pct >= 0.05:
        return "Amber", f"{k['blocked']} blocked and {k['overdue']} overdue of {k['total']} tasks"
    return "Green", "No blocked tasks and overdue work is under 5%"


def _plural(n, word):
    return f"{n} {word}{'' if n == 1 else 's'}"


def _highlights(r):
    k = r.kpis
    items = [f"{k['done']} of {k['total']} tasks complete ({k['completion_pct']}%); "
             f"{k['in_progress']} in progress, {k['not_started']} not started."]
    if k["avg_progress"] is not None:
        items.append(f"Average progress across all tasks is {k['avg_progress']}%.")
    if k["blocked"]:
        names = ", ".join(r.blocked["task"].head(3))
        more = f" and {k['blocked'] - 3} more" if k["blocked"] > 3 else ""
        items.append(f"{_plural(k['blocked'], 'task')} blocked: {names}{more}.")
    if k["overdue"]:
        worst = r.overdue.iloc[0]
        items.append(f"{_plural(k['overdue'], 'task')} overdue; the oldest is "
                     f"\"{worst['task']}\" at {_plural(int(worst['days_overdue']), 'day')} late.")
    if k["due_soon"]:
        items.append(f"{_plural(k['due_soon'], 'task')} due in the next {DUE_SOON_DAYS} days.")
    if r.by_owner is not None:
        overdue = r.by_owner["Overdue"]
        top = overdue.max()
        # Only call someone out when they clearly carry the most overdue work.
        if top >= 2 and (overdue == top).sum() == 1:
            items.append(f"{overdue.idxmax()} holds the most overdue work "
                         f"({_plural(int(top), 'task')}).")
    if k["on_hold"]:
        items.append(f"{_plural(k['on_hold'], 'task')} on hold.")
    return items
