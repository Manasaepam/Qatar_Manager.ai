# Module 09 Completion Report

## Tracked Files
```
.github/agents/.version
.github/agents/azure-debug-generate/.metadata.json
.github/agents/azure-debug-generate/instructions.md
.github/agents/azure-debug-generate/references/api-test-collections.md
.github/agents/azure-debug-generate/references/emulators/_template.md
.github/agents/azure-debug-generate/references/emulators/azurite.md
.github/agents/azure-debug-generate/references/emulators/postgres.md
.github/agents/azure-debug-generate/references/generate.md
.github/agents/azure-debug-generate/references/limited-support.md
.github/agents/azure-debug-generate/references/migrations.md
.github/agents/azure-debug-generate/references/multi-service.md
.github/agents/azure-debug-generate/references/preflight.md
.github/agents/azure-debug-generate/references/project-types/_template.md
.github/agents/azure-debug-generate/references/project-types/frontend-spa/debug-adapters/_template.md
.github/agents/azure-debug-generate/references/project-types/frontend-spa/debug-adapters/blazorwasm.md
.github/agents/azure-debug-generate/references/project-types/frontend-spa/debug-adapters/chromium.md
.github/agents/azure-debug-generate/references/project-types/frontend-spa/frontend-spa.md
.github/agents/azure-debug-generate/references/project-types/functions.md
.github/agents/azure-debug-generate/references/runtimes/_template.md
.github/agents/azure-debug-generate/references/runtimes/dotnet.md
.github/agents/azure-debug-generate/references/runtimes/node.md
.github/agents/azure-debug-generate/references/runtimes/python.md
.github/agents/azure-debug-generate/references/validation.md
.github/agents/azure-debug-plan/.metadata.json
.github/agents/azure-debug-plan/instructions.md
.github/agents/azure-debug-plan/references/classify.md
.github/agents/azure-debug-plan/references/inventory.md
.github/agents/azure-debug-plan/references/migrations.md
.github/agents/azure-debug-plan/references/multi-service.md
.github/agents/azure-debug-plan/references/plan-template.md
.github/agents/azure-debug-plan/references/project-types.md
.github/agents/azure-debug-plan/references/runtimes.md
.github/agents/azure-deploy/.metadata.json
.github/agents/azure-deploy/cor-references/migration-access.md
.github/agents/azure-deploy/deploy/instructions.md
.github/agents/azure-deploy/deploy/references/approval-gate-template.md
.github/agents/azure-deploy/deploy/references/blocked-patterns.md
.github/agents/azure-deploy/deploy/references/code-deployment-appservice.md
.github/agents/azure-deploy/deploy/references/code-deployment-container-apps.md
.github/agents/azure-deploy/deploy/references/code-deployment-functions-flex.md
.github/agents/azure-deploy/deploy/references/code-deployment-swa.md
.github/agents/azure-deploy/deploy/references/database-post-deploy.md
.github/agents/azure-deploy/deploy/references/deploy-checklist-template.md
.github/agents/azure-deploy/deploy/references/deploy-safety.md
.github/agents/azure-deploy/deploy/references/deploy-schemas.ts
.github/agents/azure-deploy/deploy/references/error-classification.md
.github/agents/azure-deploy/deploy/references/health-check-patterns.md
.github/agents/azure-deploy/deploy/references/mcp-tools.md
.github/agents/azure-deploy/deploy/references/portal-links.md
.github/agents/azure-deploy/deploy/references/preflight-checks.md
.github/agents/azure-deploy/deploy/references/subagent-preflight.md
.github/agents/azure-deploy/deploy/references/subscription-resolution.md
.github/agents/azure-deploy/deploy/references/validation-rubric.md
.github/agents/azure-deploy/instructions.md
.github/agents/azure-deploy/prepare/instructions.md
.github/agents/azure-deploy/prepare/references/deploy-strategy.md
.github/agents/azure-deploy/prepare/references/mcp-tools.md
.github/agents/azure-deploy/prepare/references/prepare-schemas.ts
.github/agents/azure-deploy/prepare/references/naming-patterns.md
.github/agents/azure-deploy/prepare/references/pricing-guide-services.md
.github/agents/azure-deploy/prepare/references/pricing-guide.md
.github/agents/azure-deploy/prepare/references/service-mapping.md
.github/agents/azure-deploy/prepare/references/sku-matrix.md
.github/agents/azure-deploy/prepare/references/sku-quota-validation.md
.github/agents/azure-deploy/prepare/references/subagent-pricing.md
.github/agents/azure-deploy/prepare/references/subagent-quota.md
.github/agents/azure-deploy/prepare/references/validation-rubric.md
.github/agents/azure-deploy/prereq/instructions.md
.github/agents/azure-deploy/prereq/references/build-check.md
.github/agents/azure-deploy/prereq/references/cloud-sdk-migration.md
.github/agents/azure-deploy/prereq/references/completeness-check.md
.github/agents/azure-deploy/prereq/references/component-mapping.md
.github/agents/azure-deploy/prereq/references/dependency-compatibility.md
.github/agents/azure-deploy/prereq/references/deployability-check.md
.github/agents/azure-deploy/prereq/references/prereq-artifacts.md
.github/agents/azure-deploy/prereq/references/prereq-schemas.ts
.github/agents/azure-deploy/prereq/references/readiness-gate.md
.github/agents/azure-deploy/prereq/references/remediation-protocol.md
.github/agents/azure-deploy/prereq/references/session-protocol.md
.github/agents/azure-deploy/prereq/references/session-schemas.ts
.github/agents/azure-deploy/prereq/references/subscription-resolution.md
.github/agents/azure-deploy/prereq/references/subagent-starter-scaffold.md
.github/agents/azure-deploy/prereq/references/zero-code-path.md
.github/agents/azure-deploy/references/approval-gates.md
.github/agents/azure-deploy/references/azd-template-routing.md
.github/agents/azure-deploy/references/handoff-protocol.md
.github/agents/azure-deploy/references/iac-resources.md
.github/agents/azure-deploy/references/intent-gathering.md
.github/agents/azure-deploy/references/mcp-tool-reference.md
.github/agents/azure-deploy/references/pipeline-rules-runtime.md
.github/agents/azure-deploy/references/pipeline-rules.md
.github/agents/azure-deploy/references/session-protocol.md
.github/agents/azure-deploy/references/session-schemas.ts
.github/agents/azure-deploy/references/subscription-resolution.md
.github/agents/azure-deploy/scaffold/instructions.md
.github/agents/azure-deploy/scaffold/references/bicep-app-service.md
.github/agents/azure-deploy/scaffold/references/bicep-container-apps.md
.github/agents/azure-deploy/scaffold/references/bicep-functions-flex.md
.github/agents/azure-deploy/scaffold/references/bicep-patterns-data.md
.github/agents/azure-deploy/scaffold/references/bicep-patterns-security.md
.github/agents/azure-deploy/scaffold/references/bicep-patterns.md
.github/agents/azure-deploy/scaffold/references/bicep-swa.md
.github/agents/azure-deploy/scaffold/references/cicd-pipelines.md
.github/agents/azure-deploy/scaffold/references/dockerfile-generation.md
.github/agents/azure-deploy/scaffold/references/env-var-secrets.md
.github/agents/azure-deploy/scaffold/references/error-handling.md
.github/agents/azure-deploy/scaffold/references/iac-generation-rules.md
.github/agents/azure-deploy/scaffold/references/mcp-tools.md
.github/agents/azure-deploy/scaffold/references/rbac-roles.md
.github/agents/azure-deploy/scaffold/references/scaffold-healing-rules.md
.github/agents/azure-deploy/scaffold/references/scaffold-schemas.ts
.github/agents/azure-deploy/scaffold/references/self-healing.md
.github/agents/azure-deploy/scaffold/references/self-review-checklist.md
.github/agents/azure-deploy/scaffold/references/self-review-procedure.md
.github/agents/azure-deploy/scaffold/references/subagent-iac-gen.md
.github/agents/azure-deploy/scaffold/references/subagent-review.md
.github/agents/azure-deploy/scaffold/references/subagent-validate.md
.github/agents/azure-deploy/scaffold/references/terraform-patterns.md
.github/agents/azure-deploy/scaffold/references/validation-and-manifest.md
.github/agents/azure-deploy/scaffold/scripts/scaffold-conformance.ps1
.github/agents/azure-deploy/scaffold/scripts/scaffold-conformance.sh
.github/agents/azure-project-integrate/.metadata.json
.github/agents/azure-project-integrate/instructions.md
.github/agents/azure-project-integrate/references/end-to-end.md
.github/agents/azure-project-integrate/references/migrations.md
.github/agents/azure-project-integrate/references/smoke-test.md
.github/agents/azure-project-integrate/references/wire-live-data.md
.github/agents/azure-project-plan/.metadata.json
.github/agents/azure-project-plan/instructions.md
.github/agents/azure-project-plan/plan.md
.github/agents/azure-project-plan/references/html-preview.md
.github/agents/azure-project-plan/requirements.md
.github/agents/azure-project-scaffold/.metadata.json
.github/agents/azure-project-scaffold/instructions.md
.github/agents/azure-project-scaffold/references/frontend-preview-steps.md
.github/agents/azure-project-scaffold/references/frontend-quality-bar.md
.github/agents/azure-project-scaffold/references/sub-agent-strategy.md
.github/agents/azure-project-scaffold/references/testing.md
.github/agents/shared-references/.metadata.json
.github/agents/shared-references/architecture.md
.github/agents/shared-references/database-integrity.md
.github/agents/shared-references/error-handling.md
.github/agents/shared-references/examples/service-abstraction-examples.md
.github/agents/shared-references/frontend-patterns.md
.github/agents/shared-references/frontend-quality-bar.md
.github/agents/shared-references/prerequisites.md
.github/agents/shared-references/resilience.md
.github/agents/shared-references/runtimes/dotnet.md
.github/agents/shared-references/runtimes/python.md
.github/agents/shared-references/runtimes/typescript.md
.github/agents/shared-references/seed-data.md
.github/agents/shared-references/service-abstraction.md
.github/prompts/weekly-status-report.prompt.md
.gitignore
.vscode/settings.json
JIRA_SPRINT_DASHBOARD_SETUP.md
PROJECT_IDEAS.md
README.md
STATUS_REPORT_TEMPLATE.md
backlog.md
calculator.py
calculator/main.py
calculator/operations.py
git-report.txt
hello.txt
main.py
project_spec.md
report-generator/README.md
report-generator/app.py
report-generator/report/__init__.py
report-generator/report/analysis.py
report-generator/report/charts.py
report-generator/report/excel_export.py
report-generator/report/loader.py
report-generator/report/pdf_export.py
report-generator/requirements.txt
report-generator/sample_data/sample_tasks.csv
report-generator/static/style.css
report-generator/templates/base.html
report-generator/templates/index.html
report-generator/templates/map.html
report-generator/templates/report.html
work/module-03-report.md
```

## Backlog Commit History
```
cc74505 (HEAD -> main) Add burndown implementation backlog
```

## backlog.md Contents
```
# Team-Member Burndown Dashboard Backlog

**Scope:** Full implementation of `project_spec.md`, organized as feature-sized work items. All boxes are unchecked for planning. Resolve the decision items in Setup before starting dependent work.

**Acceptance convention:** Each Core Features and Integration item is complete when its **Done when** result is demonstrated and recorded. Resolve every listed **Depends on** decision or prerequisite before starting that item.

## Decisions Made

### Product

- **Sprint history:** Show the last three completed sprints across the Jira project, with board filtering.
- **Scope-change baseline:** Compare changes against the kickoff scope. Any new story or requirement counts as a scope change.
- **Conflicting duplicates:** Resolve conflicting issue-key rows using board precedence and preserve board provenance. The authoritative board or precedence order is still to be defined.

### Backlog Approach

- **Coverage:** Plan for the full specification.
- **Phasing:** Track unresolved decisions early and make dependent work explicit.
- **Task size:** Use feature-sized backlog items.

### Open Decision Details

- Define the threshold and presentation for a "major deviation" from kickoff scope.
- Define the authoritative board or precedence order for duplicate conflicts.
- Define the active-sprint default when multiple project boards have active sprints.

## Phase 1: Setup

- [ ] **Confirm Jira export contract:** Obtain representative exports and confirm board IDs, sprint IDs/names/dates, issue-key uniqueness, status-category values, story-point field, account-ID field, and actual column names. **Status:** blocked until a sanitized Jira export and board/sprint/calendar metadata are provided.
- [ ] **Define scope-change warning threshold:** **Decision recorded:** compare changes with kickoff scope; any new story or requirement counts as a scope change. Define what qualifies as a "major deviation" and how the warning is presented, then record the rule for implementation and testing.
- [ ] **Define conflicting duplicate resolution:** **Decision recorded:** use board precedence. Define the authoritative board or precedence order for each conflict and how the decision is surfaced while preserving board provenance.
- [x] **Define sprint-history scope:** Show the last three completed sprints project-wide, with board filtering.
- [ ] **Define active-sprint default across boards:** Decide which sprint is selected when multiple project boards have an active sprint, and what to show when the selected board has no active sprint.
- [ ] **Confirm sprint calendar:** Define the two-week workday schedule, India Standard Time handling, sprint kickoff/end dates, and applicable holiday calendar; identify the source of sprint metadata.
- [ ] **Supply and approve the roster:** Obtain the 16-member CSV with Jira account IDs, display names, and active flags; agree how membership changes are handled. **Status:** blocked; the roster file is not available yet.
- [ ] **Choose identity and authorization mapping:** Confirm the company OIDC/SSO provider and the approved group or claim used to distinguish read-only team viewers from Scrum Masters.
- [ ] **Choose hosting and persistence:** Confirm the internal hosting target, whether the database is single-instance or shared, and whether SQLite is acceptable or PostgreSQL is required. **Status:** decision pending.
- [ ] **Agree operational policies:** Set snapshot retention, backup/recovery expectations, audit fields, upload size limits, and handling of unnecessary personal data in Jira exports.
- [ ] **Record decisions and configuration:** Document confirmed board/sprint metadata, CSV mappings, calendar, identity claims, scope-change threshold, duplicate resolution, sprint-history scope, database choice, and secrets/configuration sources without committing credentials.
- [ ] **Prepare the application foundation:** Keep burndown import/calculation code separate from the existing status-report analysis; add migrations and pin the selected browser charting asset for local serving.

## Phase 2: Core Features

- [ ] **Create the burndown persistence model:** Add team member, board, sprint, snapshot, and snapshot-issue records, including source filename, uploader, upload time, validation result, and board provenance. **Done when:** migrations create the model and uniqueness constraints on a clean database. **Depends on:** approved persistence choice and audit fields.
- [ ] **Enforce snapshot identity and deduplication:** Add uniqueness for board, sprint, snapshot date, and issue key; define team-level cross-board issue-key deduplication and preserve conflicting source rows for review. **Done when:** duplicate snapshots cannot be stored and team totals follow the agreed conflict rule with provenance available. **Depends on:** persistence model and duplicate-resolution decision.
- [ ] **Build configurable Jira CSV ingestion:** Map variable export column names to the required issue key, summary, status, status category, assignee account ID, story points, and sprint fields; accept board/date metadata from the form when absent from rows. **Done when:** approved sample exports normalize to the expected fields with a recorded mapping. **Depends on:** confirmed export contract and sprint metadata source.
- [ ] **Validate snapshot files before saving:** Reject malformed or unusable files, missing required columns, invalid metadata/dates, unknown sprints, and files with no usable issue keys; return actionable row/field errors without partial writes. **Done when:** each invalid fixture returns actionable errors and leaves stored data unchanged. **Depends on:** ingestion mapping and confirmed sprint metadata contract.
- [ ] **Handle estimates and duplicate rows explicitly:** Mark snapshots with missing story points incomplete; detect duplicate issue keys and report disagreements instead of silently treating missing values as zero or choosing conflicting values. **Done when:** incomplete snapshots and duplicate conflicts are visible and never silently distort totals. **Depends on:** validation rules and duplicate-resolution decision.
- [ ] **Build roster CSV management:** Validate account IDs, display names, active flags, duplicate members, and the configured 16-person roster; report unknown Jira accounts and retain unassigned work in its own bucket. **Done when:** the approved roster loads and unknown/unassigned accounts are distinguishable. **Depends on:** approved roster and identity mapping.
- [ ] **Build the snapshot upload workflow:** Let Scrum Masters choose board, sprint, and IST snapshot date and upload complete end-of-workday snapshots; require a kickoff snapshot before later sprint snapshots. **Done when:** the upload workflow persists valid kickoff and daily snapshots with selected metadata and is ready to be protected by the authorization integration. **Depends on:** ingestion, roster, sprint metadata contract, and approved authorization policy.
- [ ] **Make snapshot writes safe and reviewable:** Confirm before replacing an existing board/sprint/date snapshot, validate before replacement, preserve the prior accepted data on failure, and show the latest accepted snapshot date. **Done when:** cancel, invalid replacement, and confirmed valid replacement each produce the expected stored state and UI result. **Depends on:** persistence and upload workflow.
- [ ] **Implement remaining-point calculations:** For each snapshot, sum story points for issues not in status category `Done`, grouped by the assignee in that snapshot; include every configured member and `Unassigned`. **Done when:** known fixtures produce correct daily member totals and team totals, including reassignment. **Depends on:** normalized snapshots and approved roster.
- [ ] **Implement kickoff and scope-change calculations:** Store kickoff commitment separately; identify issues added after kickoff, issues removed while not done, and estimate changes where snapshots support comparison. **Done when:** additions, removals, estimate changes, and completed work are separately represented. **Depends on:** complete snapshots and duplicate-resolution rule.
- [ ] **Implement ideal-line and workday calculations:** Calculate a linear decline from kickoff commitment to zero over the configured sprint workdays; use explicit sprint metadata/calendar and IST dates rather than fabricated dates. **Done when:** values begin at kickoff commitment, reach zero on sprint end, and skip non-workdays per the approved calendar. **Depends on:** sprint calendar and kickoff snapshot.
- [ ] **Build the sprint dashboard controls:** Provide board and sprint selectors, default to the active sprint when available, and offer the active sprint plus the last three completed sprints. **Done when:** selectors show the correct sprint set and defaults for the agreed history scope. **Depends on:** board/sprint catalog and sprint-history decision.
- [ ] **Build the burndown visualization:** Default to the team aggregate; let users select each of the 16 members or `Unassigned`; plot actual remaining points and the ideal line without automatically labeling any person at risk. **Done when:** team and member views show correct actual/ideal series and do not infer individual risk labels. **Depends on:** calculations, calendar, and dashboard controls.
- [ ] **Show data quality and tabular detail:** Make missing workdays, incomplete estimates, unknown account IDs, duplicate conflicts, suspicious scope changes, and partial-data states visible; provide accessible chart labels/tooltips and a readable values table. **Done when:** each quality condition has a visible explanation, the agreed scope-change threshold is applied, and chart values are available in the table. **Depends on:** validation results, dashboard data model, and scope-change warning decision.
- [ ] **Build CSV export:** Export selected-sprint daily remaining points by member and team, ideal values, and scope-change fields, with clear dates and snapshot/completeness context. **Done when:** exported columns and values match the selected dashboard view and calculation fixtures. **Depends on:** calculations and sprint/member selection.
- [ ] **Build PNG chart export:** Export the currently selected chart and include board, sprint, selected metric/member, and snapshot date in the image. **Done when:** exported image matches the visible selection and contains all required identifiers. **Depends on:** rendered chart and dashboard controls.

## Phase 3: Integration

- [ ] **Integrate burndown routes and services:** Connect upload, roster, dashboard, and export routes to the new importer, calculation service, and persistence layer while preserving existing status-report routes. **Done when:** each burndown workflow is reachable and existing status-report smoke tests still pass. **Depends on:** Core Features services and templates.
- [ ] **Integrate authentication and role checks:** Use approved company SSO; allow viewing to team members and restrict snapshot/roster mutations to the Scrum Master role; deny access when identity or role claims are missing or invalid. **Done when:** role-based access tests pass for viewer, Scrum Master, and denied identities. **Depends on:** approved SSO and group/claim mapping.
- [ ] **Integrate board, sprint, and calendar metadata:** Load the approved board/sprint catalog and workday calendar from the confirmed source; validate uploads and selectors against that catalog. **Done when:** uploaded metadata and UI options use the same approved catalog and calendar. **Depends on:** confirmed metadata source and sprint calendar.
- [ ] **Apply production storage configuration:** Configure the selected database for the hosting topology, run schema migrations, and verify concurrent reads/writes and uniqueness behavior for snapshot records. **Done when:** deployment starts against the chosen database and migration/concurrency checks pass. **Depends on:** hosting topology and persistence decision.
- [ ] **Add audit and retention operations:** Record uploader and validation metadata, retain active and at least three completed sprints, and ensure the existing 24-hour temporary-upload cleanup cannot delete accepted burndown snapshots. **Done when:** retention tests preserve required snapshots and audit metadata is reviewable. **Depends on:** retention policy and durable storage.
- [ ] **Deploy to the approved internal host:** Configure HTTPS, SSO redirect settings, database connectivity, secrets, and environment-specific settings without storing credentials in source or Jira files. **Done when:** approved users can access the deployed app and a production-like health check succeeds. **Depends on:** hosting, SSO, and database decisions.
- [ ] **Add operational visibility:** Log upload outcomes and validation failures without unnecessary personal data; expose health/readiness checks and actionable operational errors. **Done when:** operators can distinguish healthy/unhealthy service and diagnose representative upload failures from approved logs. **Depends on:** hosting and operational policies.

## Phase 4: Testing

- [ ] **Test CSV mapping and normalization:** Cover alternate column names, configurable mappings, encoding, malformed files, required fields, invalid dates, unknown sprint metadata, and empty issue-key sets.
- [ ] **Test roster validation:** Cover the 16 configured members, inactive members, duplicate IDs, unknown account IDs, unassigned issues, and invalid active flags.
- [ ] **Test atomic upload behavior:** Verify invalid uploads do not write or replace data; verify duplicate-date confirmation and successful replacement preserve a single accepted snapshot.
- [ ] **Test burndown calculations:** Cover `Done` categorization, reassignment between snapshots, member and team totals, `Unassigned`, kickoff commitment, ideal-line workdays, and zero-work or missing-snapshot states.
- [ ] **Test scope and data-quality rules:** Cover added/removed issues, estimate changes, missing estimates, duplicate issue keys within/across boards, conflicting duplicate handling, visible partial-data warnings, date-gap warnings, and scope-change threshold behavior.
- [ ] **Test access control:** Verify viewers can inspect and export but cannot upload or edit the roster; verify authorized Scrum Masters can perform those actions and unauthenticated/incorrectly mapped identities are denied.
- [ ] **Test application integration:** Exercise kickoff upload through daily snapshots, board/sprint/member selection, active and historical sprint views, the agreed per-board or project-wide history scope, replacement confirmation, and preserved existing status-report behavior.
- [ ] **Test exports:** Verify CSV columns and calculated values; verify PNG metadata, selected chart/metric, date labeling, and output for team and individual views.
- [ ] **Test accessibility and responsive behavior:** Check keyboard operation, chart alternatives/table access, labels, contrast, and layout at supported desktop and mobile widths.
- [ ] **Run deployment and recovery checks:** Validate migrations, database permissions/connectivity, backup restoration, retention boundaries, health checks, and startup with production-like configuration.

## Phase 5: Documentation

- [ ] **Write the uploader guide:** Explain kickoff and daily snapshot timing, board/sprint/date selection, configurable Jira column mapping, replacement confirmation, validation errors, and data-quality warnings.
- [ ] **Provide CSV examples and templates:** Document the Jira snapshot and roster schemas with safe sample rows and explain required values, `Done` status category, story points, account IDs, and active flags.
- [ ] **Write the dashboard and export guide:** Explain sprint/member selection, team totals, ideal versus actual values, scope changes, partial-data indicators, CSV contents, and PNG export metadata.
- [ ] **Write the deployment and administration guide:** Document SSO/group-to-role setup, hosting/database configuration, secret handling, migrations, roster maintenance, audit records, backup, and retention procedures.
- [ ] **Write an operations and troubleshooting runbook:** Cover failed uploads, missing snapshots, unknown accounts, incomplete estimates, duplicate conflicts, access failures, recovery, and support escalation.
- [ ] **Maintain acceptance-criteria traceability:** Link each product-spec acceptance criterion to its implementation feature and automated or manual verification evidence.
```
