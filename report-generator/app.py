"""Project status report generator - Flask web app."""
import json
import os
import re
import shutil
import time
import uuid
from datetime import date
from pathlib import Path

from flask import (Flask, abort, flash, redirect, render_template, request, send_file,
                   send_from_directory, url_for)
from io import BytesIO
from werkzeug.utils import secure_filename

from report.analysis import DUE_SOON_DAYS, HEALTH_COLORS, STATUS_COLORS, build_report
from report.excel_export import build_excel
from report.loader import ALLOWED_EXTENSIONS, FIELDS, auto_map, read_table, validate_mapping
from report.pdf_export import build_pdf

BASE_DIR = Path(__file__).parent
UPLOAD_DIR = BASE_DIR / "uploads"
SAMPLE_DIR = BASE_DIR / "sample_data"
JOB_TTL_SECONDS = 24 * 3600

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024
app.secret_key = os.environ.get("SECRET_KEY") or os.urandom(16).hex()  # flash messages only


# --- job storage: one folder per upload holding the file and a meta.json ----

def _job_dir(job_id):
    if not re.fullmatch(r"[0-9a-f]{32}", job_id):
        abort(404)
    path = UPLOAD_DIR / job_id
    if not path.is_dir():
        abort(404)
    return path


def _load_meta(job_id):
    return json.loads((_job_dir(job_id) / "meta.json").read_text(encoding="utf-8"))


def _save_meta(job_id, meta):
    (_job_dir(job_id) / "meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")


def _cleanup_old_jobs():
    if not UPLOAD_DIR.exists():
        return
    cutoff = time.time() - JOB_TTL_SECONDS
    for path in UPLOAD_DIR.iterdir():
        if path.is_dir() and path.stat().st_mtime < cutoff:
            shutil.rmtree(path, ignore_errors=True)


def _load_report(job_id):
    meta = _load_meta(job_id)
    if not meta.get("mapping"):
        return None, meta
    df = read_table(_job_dir(job_id) / meta["filename"])
    report = build_report(
        df, meta["mapping"],
        title=meta["title"], period=meta["period"],
        as_of=date.fromisoformat(meta["as_of"]), dayfirst=meta.get("dayfirst", False),
    )
    return report, meta


def _download_name(report, ext):
    stem = re.sub(r"[^\w\-]+", "_", report.title).strip("_") or "status_report"
    return f"{stem}_{report.as_of:%Y-%m-%d}.{ext}"


# --- routes ------------------------------------------------------------------

@app.get("/")
def index():
    return render_template("index.html", today=date.today().isoformat(),
                           allowed=", ".join(sorted(ALLOWED_EXTENSIONS)))


@app.post("/upload")
def upload():
    _cleanup_old_jobs()
    file = request.files.get("file")
    if not file or not file.filename:
        flash("Choose a CSV or Excel file to upload.")
        return redirect(url_for("index"))
    filename = secure_filename(file.filename) or "upload"
    ext = Path(filename).suffix.lower()
    if ext not in ALLOWED_EXTENSIONS:
        flash(f"Unsupported file type '{ext}'. Use one of: {', '.join(sorted(ALLOWED_EXTENSIONS))}.")
        return redirect(url_for("index"))

    job_id = uuid.uuid4().hex
    job_dir = UPLOAD_DIR / job_id
    job_dir.mkdir(parents=True)
    file.save(job_dir / filename)
    try:
        df = read_table(job_dir / filename)
    except Exception as exc:  # noqa: BLE001 - show any parse problem to the user
        shutil.rmtree(job_dir, ignore_errors=True)
        flash(f"Could not read that file: {exc}")
        return redirect(url_for("index"))

    try:
        as_of = date.fromisoformat(request.form.get("as_of", "")).isoformat()
    except ValueError:
        as_of = date.today().isoformat()
    meta = {
        "filename": filename,
        "title": request.form.get("title", "").strip() or "Project Status Report",
        "period": request.form.get("period", "").strip(),
        "as_of": as_of,
        "mapping": None,
        "suggested": auto_map(list(df.columns)),
    }
    _save_meta(job_id, meta)
    return redirect(url_for("map_columns", job_id=job_id))


@app.route("/map/<job_id>", methods=["GET", "POST"])
def map_columns(job_id):
    meta = _load_meta(job_id)
    df = read_table(_job_dir(job_id) / meta["filename"])
    columns = list(df.columns)

    if request.method == "POST":
        mapping = {key: request.form.get(key) or None for key, *_ in FIELDS}
        errors = validate_mapping(mapping, columns)
        if not errors:
            meta["mapping"] = mapping
            meta["dayfirst"] = request.form.get("dayfirst") == "1"
            _save_meta(job_id, meta)
            return redirect(url_for("view_report", job_id=job_id))
        for e in errors:
            flash(e)
        current = mapping
    else:
        current = meta.get("mapping") or meta["suggested"]

    preview = df.head(5).fillna("").astype(str).values.tolist()
    return render_template("map.html", job_id=job_id, meta=meta, fields=FIELDS,
                           columns=columns, current=current, preview=preview,
                           row_count=len(df))


@app.get("/report/<job_id>")
def view_report(job_id):
    report, _meta = _load_report(job_id)
    if report is None:
        return redirect(url_for("map_columns", job_id=job_id))
    return render_template("report.html", r=report, job_id=job_id,
                           status_colors=STATUS_COLORS, health_colors=HEALTH_COLORS,
                           due_soon_days=DUE_SOON_DAYS,
                           days_late=lambda t: int(t["days_overdue"]),
                           progress=lambda t: pct(t["progress"]))


@app.get("/report/<job_id>/pdf")
def download_pdf(job_id):
    report, _ = _load_report(job_id)
    if report is None:
        abort(404)
    return send_file(BytesIO(build_pdf(report)), mimetype="application/pdf",
                     as_attachment=True, download_name=_download_name(report, "pdf"))


@app.get("/report/<job_id>/xlsx")
def download_excel(job_id):
    report, _ = _load_report(job_id)
    if report is None:
        abort(404)
    return send_file(
        BytesIO(build_excel(report)),
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        as_attachment=True, download_name=_download_name(report, "xlsx"),
    )


@app.get("/sample")
def sample():
    return send_from_directory(SAMPLE_DIR, "sample_tasks.csv", as_attachment=True)


@app.template_filter("fmt_date")
def fmt_date(d):
    return d.strftime("%d %b %Y") if d is not None and d == d else ""


@app.template_filter("pct")
def pct(v):
    return "" if v is None or v != v else f"{round(v)}%"


if __name__ == "__main__":
    app.run(debug=True, port=5000)
