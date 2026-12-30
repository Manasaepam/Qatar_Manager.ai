# Module 03 Completion Report

## Git Identity
- Name: Manasa
- Email: manasasamagana_sastry@epam

## Commit History
```text
fcf1764 (HEAD -> master) Add .gitignore for temporary and generated files
 .gitignore | 17 +++++++++++++++++
 1 file changed, 17 insertions(+)
0c90fd1 Add calculator and main entry point
 .gitignore | 17 -----------------
 1 file changed, 17 deletions(-)
ab7dfd7 Initial project commit
 .github/agents/.version                            |    1 +
 .github/agents/azure-debug-generate/.metadata.json |    4 +
 .../agents/azure-debug-generate/instructions.md    |   95 ++
 .../references/api-test-collections.md             |  224 ++++
 .../references/emulators/_template.md              |   68 ++
 .../references/emulators/azurite.md                |   50 +
 .../references/emulators/postgres.md               |  123 +++
 .../azure-debug-generate/references/generate.md    |  288 ++++++
 .../references/limited-support.md                  |   74 ++
 .../azure-debug-generate/references/migrations.md  |   95 ++
 .../references/multi-service.md                    |  119 +++
 .../azure-debug-generate/references/preflight.md   |   91 ++
 .../references/project-types/_template.md          |  183 ++++
 .../frontend-spa/debug-adapters/_template.md       |   40 +
 .../frontend-spa/debug-adapters/blazorwasm.md      |   43 +
 .../frontend-spa/debug-adapters/chromium.md        |   76 ++
 .../project-types/frontend-spa/frontend-spa.md     |  183 ++++
 .../references/project-types/functions.md          |  341 ++++++
 .../references/runtimes/_template.md               |  138 +++
 .../references/runtimes/dotnet.md                  |  194 ++++
 .../references/runtimes/node.md                    |  190 ++++
 .../references/runtimes/python.md                  |  166 +++
 .../azure-debug-generate/references/validation.md  |  149 +++
 .github/agents/azure-debug-plan/.metadata.json     |    4 +
 .github/agents/azure-debug-plan/instructions.md    |   67 ++
 .../agents/azure-debug-plan/references/classify.md |   33 +
 .../azure-debug-plan/references/inventory.md       |   58 ++
 .../azure-debug-plan/references/migrations.md      |   50 +
 .../azure-debug-plan/references/multi-service.md   |   48 +
 .../azure-debug-plan/references/plan-template.md   |  222 ++++
 .../azure-debug-plan/references/project-types.md   |   75 ++
 .../agents/azure-debug-plan/references/runtimes.md |   41 +
 .github/agents/azure-deploy/.metadata.json         |    4 +
 .../cor-references/migration-access.md             |  131 +++
 .github/agents/azure-deploy/deploy/instructions.md |   65 ++
 .../deploy/references/approval-gate-template.md    |   59 ++
 .../deploy/references/blocked-patterns.md          |   36 +
 .../references/code-deployment-appservice.md       |   84 ++
 .../references/code-deployment-container-apps.md   |   98 ++
 .../references/code-deployment-functions-flex.md   |   93 ++
 .../deploy/references/code-deployment-swa.md       |   57 +
 .../deploy/references/database-post-deploy.md      |  136 +++
 .../deploy/references/deploy-checklist-template.md |  111 ++
 .../deploy/references/deploy-safety.md             |   66 ++
 .../deploy/references/deploy-schemas.ts            |  150 +++
 .../deploy/references/error-classification.md      |   62 ++
 .../deploy/references/health-check-patterns.md     |   98 ++
 .../azure-deploy/deploy/references/mcp-tools.md    |  104 ++
 .../azure-deploy/deploy/references/portal-links.md |   54 +
 .../deploy/references/preflight-checks.md          |  129 +++
 .../deploy/references/subagent-preflight.md        |   81 ++
 .github/agents/azure-deploy/instructions.md        |   80 ++
 .../agents/azure-deploy/prepare/instructions.md    |   74 ++
 .../prepare/references/deploy-strategy.md          |  124 +++
 .../azure-deploy/prepare/references/mcp-tools.md   |   87 ++
 .../prepare/references/naming-patterns.md          |   64 ++
 .../prepare/references/prepare-schemas.ts          |  201 ++++
 .../prepare/references/pricing-guide-services.md   |  200 ++++
 .../prepare/references/pricing-guide.md            |   73 ++
 .../prepare/references/service-mapping.md          |  130 +++
 .../azure-deploy/prepare/references/sku-matrix.md  |   46 +
 .../prepare/references/sku-quota-validation.md     |  108 ++
 .../prepare/references/subagent-pricing.md         |   56 +
 .../prepare/references/subagent-quota.md           |   74 ++
 .../prepare/references/validation-rubric.md        |   26 +
 .github/agents/azure-deploy/prereq/instructions.md |  131 +++
 .../azure-deploy/prereq/references/build-check.md  |   97 ++
 .../prereq/references/cloud-sdk-migration.md       |   32 +
 .../prereq/references/completeness-check.md        |   99 ++
 .../prereq/references/component-mapping.md         |  100 ++
 .../prereq/references/dependency-compatibility.md  |  143 +++
 .../prereq/references/deployability-check.md       |   48 +
 .../prereq/references/prereq-artifacts.md          |   28 +
 .../prereq/references/prereq-schemas.ts            |   87 ++
 .../prereq/references/readiness-gate.md            |  102 ++
 .../prereq/references/remediation-protocol.md      |   47 +
 .../prereq/references/session-protocol.md          |   63 ++
 .../prereq/references/session-schemas.ts           |  152 +++
 .../prereq/references/subagent-starter-scaffold.md |   70 ++
 .../prereq/references/subscription-resolution.md   |   17 +
 .../prereq/references/zero-code-path.md            |   31 +
 .../azure-deploy/references/approval-gates.md      |   86 ++
 .../references/azd-template-routing.md             |   87 ++
 .../azure-deploy/references/handoff-protocol.md    |  140 +++
 .../azure-deploy/references/iac-resources.md       |   45 +
 .../azure-deploy/references/intent-gathering.md    |   52 +
 .../azure-deploy/references/mcp-tool-reference.md  |   82 ++
 .../references/pipeline-rules-runtime.md           |   32 +
 .../azure-deploy/references/pipeline-rules.md      |   91 ++
 .../azure-deploy/references/session-protocol.md    |   64 ++
 .../azure-deploy/references/session-schemas.ts     |  152 +++
 .../references/subscription-resolution.md          |   17 +
 .../agents/azure-deploy/scaffold/instructions.md   |  193 ++++
 .../scaffold/references/bicep-app-service.md       |  113 ++
 .../scaffold/references/bicep-container-apps.md    |  189 ++++
 .../scaffold/references/bicep-functions-flex.md    |  161 +++
 .../scaffold/references/bicep-patterns-data.md     |  193 ++++
 .../scaffold/references/bicep-patterns-security.md |  187 ++++
 .../scaffold/references/bicep-patterns.md          |  226 ++++
 .../azure-deploy/scaffold/references/bicep-swa.md  |   30 +
 .../scaffold/references/cicd-pipelines.md          |    8 +
 .../scaffold/references/dockerfile-generation.md   |   77 ++
 .../scaffold/references/env-var-secrets.md         |   53 +
 .../scaffold/references/error-handling.md          |   15 +
 .../scaffold/references/iac-generation-rules.md    |   70 ++
 .../azure-deploy/scaffold/references/mcp-tools.md  |  139 +++
 .../azure-deploy/scaffold/references/rbac-roles.md |   58 ++
 .../scaffold/references/scaffold-healing-rules.md  |   49 +
 .../scaffold/references/scaffold-schemas.ts        |  115 +++
 .../scaffold/references/self-healing.md            |   23 +
 .../scaffold/references/self-review-checklist.md   |  132 +++
 .../scaffold/references/self-review-procedure.md   |   28 +
 .../scaffold/references/subagent-iac-gen.md        |  103 ++
 .../scaffold/references/subagent-review.md         |   59 ++
 .../scaffold/references/subagent-validate.md       |  104 ++
 .../scaffold/references/terraform-patterns.md      |  186 ++++
 .../scaffold/references/validation-and-manifest.md |   89 ++
 .../scaffold/references/waf-checklist.md           |   47 +
 .../scaffold/scripts/scaffold-conformance.ps1      |  256 +++++
 .../scaffold/scripts/scaffold-conformance.sh       |  270 +++++
 .../agents/azure-project-integrate/.metadata.json  |    4 +
 .../agents/azure-project-integrate/instructions.md |  220 ++++
 .../references/end-to-end.md                       |   40 +
 .../references/migrations.md                       |   56 +
 .../references/smoke-test.md                       |   58 ++
 .../references/wire-live-data.md                   |   94 ++
 .github/agents/azure-project-plan/.metadata.json   |    4 +
 .github/agents/azure-project-plan/instructions.md  |   73 ++
 .github/agents/azure-project-plan/plan.md          |  571 +++++++++++
 .../azure-project-plan/references/html-preview.md  | 1038 +++++++++++++++++++
 .github/agents/azure-project-plan/requirements.md  |  302 ++++++
 .../agents/azure-project-scaffold/.metadata.json   |    4 +
 .../agents/azure-project-scaffold/instructions.md  |  520 ++++++++++
 .../references/frontend-preview-steps.md           |  130 +++
 .../references/frontend-quality-bar.md             |  344 +++++++
 .../references/sub-agent-strategy.md               |   89 ++
 .../azure-project-scaffold/references/testing.md   |  576 +++++++++++
 .github/agents/shared-references/.metadata.json    |    4 +
 .github/agents/shared-references/architecture.md   |  586 +++++++++++
 .../agents/shared-references/database-integrity.md |  319 ++++++
 .github/agents/shared-references/error-handling.md |  479 +++++++++
 .../examples/service-abstraction-examples.md       |  304 ++++++
 .../agents/shared-references/frontend-patterns.md  |  411 ++++++++
 .../shared-references/frontend-quality-bar.md      |  373 +++++++
 .github/agents/shared-references/prerequisites.md  |  286 ++++++
 .github/agents/shared-references/resilience.md     |  289 ++++++
 .../agents/shared-references/runtimes/dotnet.md    | 1084 ++++++++++++++++++++
 .../agents/shared-references/runtimes/python.md    |  646 ++++++++++++
 .../shared-references/runtimes/typescript.md       |  563 ++++++++++
 .github/agents/shared-references/seed-data.md      |  300 ++++++
 .../shared-references/service-abstraction.md       |  341 ++++++
 .gitignore                                         |   17 +
 .vscode/settings.json                              |    4 +
 GitHub-Copilot-windows-x64-setup (1).exe           |  Bin 0 -> 426499520 bytes
 GrokBuildUserSetup-x64-3.36.19.exe                 |  Bin 0 -> 182675416 bytes
 README.md                                          |   25 +
 _scratch/report.html                               | 1019 ++++++++++++++++++
 _scratch/report.pdf                                |  170 +++
 _scratch/report.xlsx                               |  Bin 0 -> 19776 bytes
 calculator.py                                      |   16 +
 main.py                                            |   16 +
 report-generator/README.md                         |   59 ++
 report-generator/app.py                            |  200 ++++
 report-generator/report/__init__.py                |    1 +
 report-generator/report/analysis.py                |  262 +++++
 report-generator/report/charts.py                  |   85 ++
 report-generator/report/excel_export.py            |  212 ++++
 report-generator/report/loader.py                  |   89 ++
 report-generator/report/pdf_export.py              |  230 +++++
 report-generator/requirements.txt                  |    5 +
 report-generator/sample_data/sample_tasks.csv      |   29 +
 report-generator/static/style.css                  |  164 +++
 report-generator/templates/base.html               |   25 +
 report-generator/templates/index.html              |   36 +
 report-generator/templates/map.html                |   42 +
 report-generator/templates/report.html             |  205 ++++
 .../2057e625f44c481787d1c32c08696509/meta.json     |   27 +
 .../sample_tasks.csv                               |   29 +
 .../260a0bea103844589dcad8267852b2b1/meta.json     |   27 +
 .../sample_tasks.csv                               |   29 +
 .../4884da0b65a4432d876182a51a8ca379/meta.json     |   21 +
 .../4884da0b65a4432d876182a51a8ca379/min.xlsx      |  Bin 0 -> 4892 bytes
 .../a3793d4df94a41c794ea1898cb2d9f1e/meta.json     |   27 +
 .../sample_tasks.csv                               |   29 +
 work/module-03-report.md                           |  407 ++++++++
 185 files changed, 25377 insertions(+)
```

## Commit Count
3

## .gitignore Contents
```gitignore
# Environment variables
.env

# Python bytecode and caches
__pycache__/
*.py[cod]

# Virtual environments
.venv/
venv/
env/

# Packaging and test artifacts
build/
dist/
*.egg-info/
.pytest_cache/
# Temporary files
_scratch/

# Uploaded reports
report-generator/uploads/

# Python cache
__pycache__/
*.pyc

# Installer files
*.exe
*.msi


# Environment files
.env
.venv/
```

## Tracked Files
```text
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
.github/agents/azure-deploy/instructions.md
.github/agents/azure-deploy/prepare/instructions.md
.github/agents/azure-deploy/prepare/references/deploy-strategy.md
.github/agents/azure-deploy/prepare/references/mcp-tools.md
.github/agents/azure-deploy/prepare/references/naming-patterns.md
.github/agents/azure-deploy/prepare/references/prepare-schemas.ts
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
.github/agents/azure-deploy/prereq/references/subagent-starter-scaffold.md
.github/agents/azure-deploy/prereq/references/subscription-resolution.md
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
.github/agents/azure-deploy/scaffold/references/waf-checklist.md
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
.gitignore
.vscode/settings.json
GitHub-Copilot-windows-x64-setup (1).exe
GrokBuildUserSetup-x64-3.36.19.exe
README.md
_scratch/report.html
_scratch/report.pdf
_scratch/report.xlsx
calculator.py
main.py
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
report-generator/uploads/2057e625f44c481787d1c32c08696509/meta.json
report-generator/uploads/2057e625f44c481787d1c32c08696509/sample_tasks.csv
report-generator/uploads/260a0bea103844589dcad8267852b2b1/meta.json
report-generator/uploads/260a0bea103844589dcad8267852b2b1/sample_tasks.csv
report-generator/uploads/4884da0b65a4432d876182a51a8ca379/meta.json
report-generator/uploads/4884da0b65a4432d876182a51a8ca379/min.xlsx
report-generator/uploads/a3793d4df94a41c794ea1898cb2d9f1e/meta.json
report-generator/uploads/a3793d4df94a41c794ea1898cb2d9f1e/sample_tasks.csv
work/module-03-report.md
```

## Working Tree Status
```text
 M .gitignore
?? git-report.txt
 M work/module-03-report.md
```