# Team-Member Burndown Chart: Technical Specification

## 1. Purpose

Build a team-member burndown dashboard for the Beyond Business team of 16 people. The dashboard helps the Scrum Master compare remaining story points against the sprint's ideal pace, inspect individual workloads, and understand scope changes without automatically labeling individuals as at risk.

## 2. Users and Access

- **Team members:** View the dashboard and export chart/data.
- **Scrum Masters:** View the dashboard, upload daily snapshots, and maintain the roster.
- **Authentication:** Company SSO.
- **Authorization:** Team viewers are read-only; snapshot and roster uploads require the Scrum Master role.
- **Hosting:** Approved internal hosting accessible to the team.

## 3. Product Scope

- Extend the existing Flask application in `report-generator/`.
- Source project: Jira project `EPMCDMETST`, covering all project boards.
- Jira data is supplied as CSV exports through a browser upload screen; the app does not call Jira APIs or store Jira credentials.
- Show the active sprint and the last three completed sprints.
- Sprint duration is two weeks, displayed as workdays only, using India Standard Time (IST).
- Always show all 16 configured team members, including members with no work, plus an `Unassigned` bucket.
- Default visualization is the team total with an individual-member selector.
- Provide CSV data export and PNG chart export.

## 4. Functional Requirements

### 4.1 Snapshot and roster uploads

- A Scrum Master selects the board, sprint, and snapshot date in IST, then uploads a complete Jira CSV export.
- Upload one complete snapshot per board, sprint, and workday. Require a kickoff snapshot before sprint work begins to establish the original commitment.
- A snapshot represents end-of-workday state. The UI shows the last accepted snapshot date and warns when a workday is missing.
- Re-uploading an existing board/sprint/date requires confirmation before replacing that snapshot.
- Validate required columns and values before saving. Invalid uploads show actionable errors and do not partially update stored data.
- A separate roster CSV maps Jira account IDs to display names and active membership. Unknown account IDs are reported for roster correction; unassigned issues remain in the `Unassigned` bucket.

### 4.2 Burndown visualization

- Provide board and sprint selectors, defaulting to the active sprint where available.
- Show the team aggregate by default and allow selecting any of the 16 members or `Unassigned`.
- Plot actual remaining story points from each daily snapshot and an ideal line from kickoff commitment to zero over the sprint's workdays.
- Use Jira status category `Done` as the completion rule.
- Attribute remaining points to the issue's assignee in each snapshot, so reassignment appears as workload movement.
- Track kickoff commitment separately from current scope. Identify issues added or removed after kickoff and report estimate changes where the snapshots support them.
- Do not automatically flag a person as at risk based on deviation from the ideal line; show the comparison only.
- Include accessible chart labels/tooltips and a tabular data view for values that are not readable from the chart alone.

### 4.3 Exports

- CSV export contains the selected sprint's daily remaining points by member and team, ideal values, and scope-change fields.
- PNG export contains the currently selected chart and identifies the board, sprint, metric, and snapshot date.

## 5. Data Contract

### 5.1 Jira snapshot CSV

Each upload must represent the full sprint issue set for one board and one snapshot date. Required fields:

| Field | Purpose |
| --- | --- |
| Issue key | Stable issue identity and deduplication |
| Summary | Human-readable issue detail |
| Status | Display and workflow validation |
| Status category | Identify `Done` issues |
| Assignee account ID | Match issues to the roster |
| Story points | Calculate remaining effort |
| Sprint ID or name | Validate selected sprint |

Board, sprint, and snapshot date may be supplied in upload metadata if they are not present in every row. The importer must support a configurable CSV column mapping because Jira exports and project field names can vary.

### 5.2 Roster CSV

Required fields: Jira account ID, display name, and active flag. The roster contains the 16 Beyond Business members and is editable by Scrum Masters through the upload flow.

## 6. Calculation Rules

- **Remaining points per member and day:** Sum story points for issues not in status category `Done`, grouped by the assignee recorded in that day's snapshot.
- **Team remaining points:** Sum all member buckets plus `Unassigned`.
- **Kickoff commitment:** Sum story points in the required kickoff snapshot.
- **Ideal burndown:** Linear daily decrease from kickoff commitment to zero across the configured sprint workdays. Sprint dates and workday calendar must come from the selected sprint metadata or explicit upload metadata.
- **Scope added:** Issues first present after the kickoff snapshot.
- **Scope removed:** Kickoff issues absent from a later complete snapshot and not completed. Show separately from completed work.
- **Missing story points:** Do not silently interpret missing estimates as zero. Mark the snapshot as incomplete, report affected issue counts, and make the chart's partial-data state visible.
- **Cross-board duplicates:** Deduplicate identical issue keys within a sprint for the team aggregate and warn when duplicate rows disagree. Preserve board provenance for review.

## 7. Proposed Architecture

- **Web layer:** Extend the current Flask/Jinja application with burndown and upload routes, templates, and role checks.
- **Charting:** Add a browser-rendered line chart (proposed: pinned Chart.js asset) for responsive team/member selection and PNG export.
- **Import and calculation layer:** Add a CSV validator/normalizer and a burndown service separate from the existing status-report analysis code.
- **Persistence:** Replace the current 24-hour-only upload lifecycle for burndown data with durable snapshot storage. Proposed initial store: SQLite for the small team and low write volume; confirm the hosting platform's supported database before implementation. Use a shared production database such as PostgreSQL if the host is multi-instance.
- **Suggested entities:** `team_member`, `board`, `sprint`, `snapshot`, and `snapshot_issue`. Enforce uniqueness for `(board_id, sprint_id, snapshot_date, issue_key)` and retain source filename, uploader, and upload time for auditability.
- **Retention:** Retain enough snapshots to support the active sprint and at least the last three completed sprints. Final longer-term retention policy is an open operational decision.
- **Authentication:** Integrate with the approved company SSO/OIDC provider; derive viewer and Scrum Master roles from an approved group/claim mapping. Do not store credentials in source code or uploaded files.

## 8. Data Quality and Failure States

- Reject malformed CSVs, missing required columns, invalid dates, unknown sprint metadata, and snapshots with no usable issue keys.
- Warn on missing estimates, unrecognized account IDs, duplicate issue keys, date gaps, and suspiciously large scope changes.
- Keep prior accepted snapshots unchanged when an upload fails validation.
- Show an explicit empty state when no sprint or snapshot is available; never draw a fabricated trend.
- Record upload metadata and validation results without retaining unnecessary personal data from Jira exports.

## 9. Acceptance Criteria

1. A Scrum Master can authenticate with SSO, upload the kickoff snapshot, and upload a daily snapshot for a selected board/sprint/date.
2. Invalid uploads do not alter saved snapshots and explain what needs correction.
3. The dashboard shows all 16 configured members, `Unassigned`, team total, and the ideal line for the selected sprint.
4. Remaining-point calculations follow the `Done` status-category and current-assignee rules.
5. Scope additions/removals are distinct from completed work and are visible in the chart or accompanying detail.
6. Users can inspect the active sprint and the last three completed sprints, export CSV data, and export the selected chart as PNG.
7. Team members cannot upload or edit roster data; only authorized Scrum Masters can do so.
8. The dashboard identifies missing snapshots or incomplete estimates rather than implying complete data.

## 10. Open Items Before Implementation

- Supply the 16-member roster CSV with Jira account IDs and display names.
- Confirm actual board IDs, sprint identifiers, sprint dates, and Jira export column names.
- Confirm the company's approved SSO/OIDC integration and group-to-role mapping.
- Confirm the internal hosting target and whether SQLite is acceptable or PostgreSQL is required.
- Validate the status-category and story-point fields against a real export. The current Atlassian MCP connection failed authentication during discovery, so live Jira metadata could not be inspected.