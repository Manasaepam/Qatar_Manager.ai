# Module 03 Completion Report

## Git Identity
- Name: Manasa
- Email: manasasamagana_sastry@epam

## Commit History
```text
fatal: your current branch 'master' does not have any commits yet
```

## Commit Count
0 (no commits yet; `HEAD` does not exist, so `git rev-list --count HEAD` cannot resolve a revision)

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
report-generator/app.py
report-generator/report/__init__.py
report-generator/report/analysis.py
report-generator/report/charts.py
report-generator/report/excel_export.py
report-generator/report/loader.py
report-generator/report/pdf_export.py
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
```

## Working Tree Status
```text
A  .github/agents/.version
A  .github/agents/azure-debug-generate/.metadata.json
A  .github/agents/azure-debug-generate/instructions.md
A  .github/agents/azure-debug-generate/references/api-test-collections.md
A  .github/agents/azure-debug-generate/references/emulators/_template.md
A  .github/agents/azure-debug-generate/references/emulators/azurite.md
A  .github/agents/azure-debug-generate/references/emulators/postgres.md
A  .github/agents/azure-debug-generate/references/generate.md
A  .github/agents/azure-debug-generate/references/limited-support.md
A  .github/agents/azure-debug-generate/references/migrations.md
A  .github/agents/azure-debug-generate/references/multi-service.md
A  .github/agents/azure-debug-generate/references/preflight.md
A  .github/agents/azure-debug-generate/references/project-types/_template.md
A  .github/agents/azure-debug-generate/references/project-types/frontend-spa/debug-adapters/_template.md
A  .github/agents/azure-debug-generate/references/project-types/frontend-spa/debug-adapters/blazorwasm.md
A  .github/agents/azure-debug-generate/references/project-types/frontend-spa/debug-adapters/chromium.md
A  .github/agents/azure-debug-generate/references/project-types/frontend-spa/frontend-spa.md
A  .github/agents/azure-debug-generate/references/project-types/functions.md
A  .github/agents/azure-debug-generate/references/runtimes/_template.md
A  .github/agents/azure-debug-generate/references/runtimes/dotnet.md
A  .github/agents/azure-debug-generate/references/runtimes/node.md
A  .github/agents/azure-debug-generate/references/runtimes/python.md
A  .github/agents/azure-debug-generate/references/validation.md
A  .github/agents/azure-debug-plan/.metadata.json
A  .github/agents/azure-debug-plan/instructions.md
A  .github/agents/azure-debug-plan/references/classify.md
A  .github/agents/azure-debug-plan/references/inventory.md
A  .github/agents/azure-debug-plan/references/migrations.md
A  .github/agents/azure-debug-plan/references/multi-service.md
A  .github/agents/azure-debug-plan/references/plan-template.md
A  .github/agents/azure-debug-plan/references/project-types.md
A  .github/agents/azure-debug-plan/references/runtimes.md
A  .github/agents/azure-deploy/.metadata.json
A  .github/agents/azure-deploy/cor-references/migration-access.md
A  .github/agents/azure-deploy/deploy/instructions.md
A  .github/agents/azure-deploy/deploy/references/approval-gate-template.md
A  .github/agents/azure-deploy/deploy/references/blocked-patterns.md
A  .github/agents/azure-deploy/deploy/references/code-deployment-appservice.md
A  .github/agents/azure-deploy/deploy/references/code-deployment-container-apps.md
A  .github/agents/azure-deploy/deploy/references/code-deployment-functions-flex.md
A  .github/agents/azure-deploy/deploy/references/code-deployment-swa.md
A  .github/agents/azure-deploy/deploy/references/database-post-deploy.md
A  .github/agents/azure-deploy/deploy/references/deploy-checklist-template.md
A  .github/agents/azure-deploy/deploy/references/deploy-safety.md
A  .github/agents/azure-deploy/deploy/references/deploy-schemas.ts
A  .github/agents/azure-deploy/deploy/references/error-classification.md
A  .github/agents/azure-deploy/deploy/references/health-check-patterns.md
A  .github/agents/azure-deploy/deploy/references/mcp-tools.md
A  .github/agents/azure-deploy/deploy/references/portal-links.md
A  .github/agents/azure-deploy/deploy/references/preflight-checks.md
A  .github/agents/azure-deploy/deploy/references/subagent-preflight.md
A  .github/agents/azure-deploy/instructions.md
A  .github/agents/azure-deploy/prepare/instructions.md
A  .github/agents/azure-deploy/prepare/references/deploy-strategy.md
A  .github/agents/azure-deploy/prepare/references/mcp-tools.md
A  .github/agents/azure-deploy/prepare/references/naming-patterns.md
A  .github/agents/azure-deploy/prepare/references/prepare-schemas.ts
A  .github/agents/azure-deploy/prepare/references/pricing-guide-services.md
A  .github/agents/azure-deploy/prepare/references/pricing-guide.md
A  .github/agents/azure-deploy/prepare/references/service-mapping.md
A  .github/agents/azure-deploy/prepare/references/sku-matrix.md
A  .github/agents/azure-deploy/prepare/references/sku-quota-validation.md
A  .github/agents/azure-deploy/prepare/references/subagent-pricing.md
A  .github/agents/azure-deploy/prepare/references/subagent-quota.md
A  .github/agents/azure-deploy/prepare/references/validation-rubric.md
A  .github/agents/azure-deploy/prereq/instructions.md
A  .github/agents/azure-deploy/prereq/references/build-check.md
A  .github/agents/azure-deploy/prereq/references/cloud-sdk-migration.md
A  .github/agents/azure-deploy/prereq/references/completeness-check.md
A  .github/agents/azure-deploy/prereq/references/component-mapping.md
A  .github/agents/azure-deploy/prereq/references/dependency-compatibility.md
A  .github/agents/azure-deploy/prereq/references/deployability-check.md
A  .github/agents/azure-deploy/prereq/references/prereq-artifacts.md
A  .github/agents/azure-deploy/prereq/references/prereq-schemas.ts
A  .github/agents/azure-deploy/prereq/references/readiness-gate.md
A  .github/agents/azure-deploy/prereq/references/remediation-protocol.md
A  .github/agents/azure-deploy/prereq/references/session-protocol.md
A  .github/agents/azure-deploy/prereq/references/session-schemas.ts
A  .github/agents/azure-deploy/prereq/references/subagent-starter-scaffold.md
A  .github/agents/azure-deploy/prereq/references/subscription-resolution.md
A  .github/agents/azure-deploy/prereq/references/zero-code-path.md
A  .github/agents/azure-deploy/references/approval-gates.md
A  .github/agents/azure-deploy/references/azd-template-routing.md
A  .github/agents/azure-deploy/references/handoff-protocol.md
A  .github/agents/azure-deploy/references/iac-resources.md
A  .github/agents/azure-deploy/references/intent-gathering.md
A  .github/agents/azure-deploy/references/mcp-tool-reference.md
A  .github/agents/azure-deploy/references/pipeline-rules-runtime.md
A  .github/agents/azure-deploy/references/pipeline-rules.md
A  .github/agents/azure-deploy/references/session-protocol.md
A  .github/agents/azure-deploy/references/session-schemas.ts
A  .github/agents/azure-deploy/references/subscription-resolution.md
A  .github/agents/azure-deploy/scaffold/instructions.md
A  .github/agents/azure-deploy/scaffold/references/bicep-app-service.md
A  .github/agents/azure-deploy/scaffold/references/bicep-container-apps.md
A  .github/agents/azure-deploy/scaffold/references/bicep-functions-flex.md
A  .github/agents/azure-deploy/scaffold/references/bicep-patterns-data.md
A  .github/agents/azure-deploy/scaffold/references/bicep-patterns-security.md
A  .github/agents/azure-deploy/scaffold/references/bicep-patterns.md
A  .github/agents/azure-deploy/scaffold/references/bicep-swa.md
A  .github/agents/azure-deploy/scaffold/references/cicd-pipelines.md
A  .github/agents/azure-deploy/scaffold/references/dockerfile-generation.md
A  .github/agents/azure-deploy/scaffold/references/env-var-secrets.md
A  .github/agents/azure-deploy/scaffold/references/error-handling.md
A  .github/agents/azure-deploy/scaffold/references/iac-generation-rules.md
A  .github/agents/azure-deploy/scaffold/references/mcp-tools.md
A  .github/agents/azure-deploy/scaffold/references/rbac-roles.md
A  .github/agents/azure-deploy/scaffold/references/scaffold-healing-rules.md
A  .github/agents/azure-deploy/scaffold/references/scaffold-schemas.ts
A  .github/agents/azure-deploy/scaffold/references/self-healing.md
A  .github/agents/azure-deploy/scaffold/references/self-review-checklist.md
A  .github/agents/azure-deploy/scaffold/references/self-review-procedure.md
A  .github/agents/azure-deploy/scaffold/references/subagent-iac-gen.md
A  .github/agents/azure-deploy/scaffold/references/subagent-review.md
A  .github/agents/azure-deploy/scaffold/references/subagent-validate.md
A  .github/agents/azure-deploy/scaffold/references/terraform-patterns.md
A  .github/agents/azure-deploy/scaffold/references/validation-and-manifest.md
A  .github/agents/azure-deploy/scaffold/references/waf-checklist.md
A  .github/agents/azure-deploy/scaffold/scripts/scaffold-conformance.ps1
A  .github/agents/azure-deploy/scaffold/scripts/scaffold-conformance.sh
A  .github/agents/azure-project-integrate/.metadata.json
A  .github/agents/azure-project-integrate/instructions.md
A  .github/agents/azure-project-integrate/references/end-to-end.md
A  .github/agents/azure-project-integrate/references/migrations.md
A  .github/agents/azure-project-integrate/references/smoke-test.md
A  .github/agents/azure-project-integrate/references/wire-live-data.md
A  .github/agents/azure-project-plan/.metadata.json
A  .github/agents/azure-project-plan/instructions.md
A  .github/agents/azure-project-plan/plan.md
A  .github/agents/azure-project-plan/references/html-preview.md
A  .github/agents/azure-project-plan/requirements.md
A  .github/agents/azure-project-scaffold/.metadata.json
A  .github/agents/azure-project-scaffold/instructions.md
A  .github/agents/azure-project-scaffold/references/frontend-preview-steps.md
A  .github/agents/azure-project-scaffold/references/frontend-quality-bar.md
A  .github/agents/azure-project-scaffold/references/sub-agent-strategy.md
A  .github/agents/azure-project-scaffold/references/testing.md
A  .github/agents/shared-references/.metadata.json
A  .github/agents/shared-references/architecture.md
A  .github/agents/shared-references/database-integrity.md
A  .github/agents/shared-references/error-handling.md
A  .github/agents/shared-references/examples/service-abstraction-examples.md
A  .github/agents/shared-references/frontend-patterns.md
A  .github/agents/shared-references/frontend-quality-bar.md
A  .github/agents/shared-references/prerequisites.md
A  .github/agents/shared-references/resilience.md
A  .github/agents/shared-references/runtimes/dotnet.md
A  .github/agents/shared-references/runtimes/python.md
A  .github/agents/shared-references/runtimes/typescript.md
A  .github/agents/shared-references/seed-data.md
A  .github/agents/shared-references/service-abstraction.md
A  .gitignore
A  .vscode/settings.json
A  "GitHub-Copilot-windows-x64-setup (1).exe"
A  GrokBuildUserSetup-x64-3.36.19.exe
AM README.md
A  _scratch/report.html
A  _scratch/report.pdf
A  _scratch/report.xlsx
AM calculator.py
AM main.py
A  report-generator/app.py
A  report-generator/report/__init__.py
A  report-generator/report/analysis.py
A  report-generator/report/charts.py
A  report-generator/report/excel_export.py
A  report-generator/report/loader.py
A  report-generator/report/pdf_export.py
A  report-generator/sample_data/sample_tasks.csv
A  report-generator/static/style.css
A  report-generator/templates/base.html
A  report-generator/templates/index.html
A  report-generator/templates/map.html
A  report-generator/templates/report.html
A  report-generator/uploads/2057e625f44c481787d1c32c08696509/meta.json
A  report-generator/uploads/2057e625f44c481787d1c32c08696509/sample_tasks.csv
A  report-generator/uploads/260a0bea103844589dcad8267852b2b1/meta.json
A  report-generator/uploads/260a0bea103844589dcad8267852b2b1/sample_tasks.csv
A  report-generator/uploads/4884da0b65a4432d876182a51a8ca379/meta.json
A  report-generator/uploads/4884da0b65a4432d876182a51a8ca379/min.xlsx
A  report-generator/uploads/a3793d4df94a41c794ea1898cb2d9f1e/meta.json
A  report-generator/uploads/a3793d4df94a41c794ea1898cb2d9f1e/sample_tasks.csv
?? work/
```