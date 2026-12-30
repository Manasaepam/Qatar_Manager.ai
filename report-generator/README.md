# Status Report Generator

Upload a task list (CSV or Excel) and get a team/project status report: overall
health, KPIs, highlights, status and workload charts, and blocked / overdue /
due-soon lists. Preview it in the browser, then download it as **PDF** or **Excel**.

## Run it

```bash
py -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python app.py
```

Open http://127.0.0.1:5000 and upload `sample_data/sample_tasks.csv` to try it.

## Input file

One row per task. Only **task** and **status** are required; the rest unlock
more sections of the report. Column names don't need to match exactly. The
mapping screen guesses them and lets you correct them.

| Field | Example column names | Used for |
|---|---|---|
| Task * | Task, Title, Summary | every table |
| Status * | Status, State | everything |
| Owner | Owner, Assignee, Assigned To | workload by owner |
| Project / workstream | Workstream, Project, Epic | progress by workstream |
| Priority | Priority, Severity | by-priority table |
| Due date | Due Date, Deadline, Target Date | overdue / due-soon lists |
| % complete | % Complete, Progress (`45%`, `45`, or `0.45`) | average progress |
| Notes / risks | Notes, Comments, Risks | blocked list, task tables |

Free-text statuses are grouped into **Done, In Progress, On Hold, Not Started,
Blocked**. For example, *Closed*, *WIP*, *In Review*, *To Do*, *Backlog*,
*Stuck*. Anything unrecognised shows up as *Other*, with the original value kept
in the Excel "All Tasks" sheet. Edit `_STATUS_WORDS` in `report/analysis.py` to
teach it your team's terms.

## Health rule

- **Red**: ≥10% of tasks blocked, or ≥20% overdue
- **Amber**: any task blocked, or ≥5% overdue
- **Green**: otherwise

Change it in `_health()` in `report/analysis.py`.

## Layout

```
app.py                 Flask routes: upload → map columns → preview → download
report/loader.py       read CSV/Excel, auto-detect column mapping
report/analysis.py     normalise statuses, compute KPIs, health, highlights
report/charts.py       matplotlib charts for the PDF
report/pdf_export.py   PDF (reportlab)
report/excel_export.py Excel workbook with native charts (openpyxl)
templates/, static/    web UI
uploads/               uploaded files, one folder per upload, deleted after 24h
```
