---
name: Implement CSV Ingestion
description: "Extend the schema-driven CSV ingestion and validation workflows safely."
tools: []
---
- Use this instruction when adding a CSV type, changing mappings or validation rules, or updating CSV upload, review, download, or save behavior in `report-generator/`.
- Read `report-generator/README.md` and the relevant JSON schema under `report-generator/csv_ingestion/schemas/` before changing behavior; use redacted sample data for new cases.
- Reuse `report-generator/csv_ingestion/engine.py` for inspection, mapping, validation, duplicate checks, warnings, and artifacts; do not copy this logic into routes or the legacy task-report loader.
- Register each CSV type with a separate JSON schema that defines field keys, labels, aliases, required/nullability rules, data types, formats, allowed values, unique keys, and row validators.
- Keep the workflow ordered: inspect UTF-8 CSV and headers, map fields, require mapping confirmation, validate every row, present summary/errors/warnings, then save valid rows only after explicit user confirmation.
- Preserve source row identity and original values except schema-standardized headers and configured safety transformations; never silently drop invalid rows.
- Keep formula injection protection on generated CSV artifacts, and do not write employee values or row contents to logs or audit records.
- Keep imports and validated outputs in configured runtime directories; retain durable accepted data separately from expiring staging uploads.
- Require the configured authorization callback for import and mutation routes; allow the debug-only development bypass only for local testing, never production.
- Add or update unit and route tests for each schema, invalid rows, mapping collisions, duplicate keys, warning/error artifacts, authorization, confirmed saves, and legacy status-report behavior.
- Before completion, run `python -m unittest discover -s tests -v` from `report-generator/` and verify the legacy `/upload` status-report flow still works.
