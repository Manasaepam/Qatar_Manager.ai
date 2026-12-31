---
name: "Weekly Jira Stakeholder Status"
description: "Draft a weekly stakeholder status report from Jira project EPMCDMETST using Atlassian MCP."
argument-hint: "Optional reporting Monday date (YYYY-MM-DD)"
agent: "agent"
---

Generate a weekly stakeholder status report for Jira project `EPMCDMETST` using the available Atlassian MCP Jira tools. This prompt is run on demand in VS Code; it does not schedule itself.

Use the reporting Monday date provided by the user, or the current date. Interpret all date windows in Asia/Kolkata. Cover accomplishments from the previous seven days and planned or due work for the next seven days.

Gather evidence with read-only Jira searches. Include:
- Accomplishments: issues resolved during the reporting period, with key, summary, and outcome.
- Delivery metrics: completed during the period, currently open, overdue, and due in the next seven days. State the query window and counts.
- Blockers and risks: blocked or highest-priority open issues, imminent due dates, and dependencies where Jira data supports them.
- Next week's plan: relevant open work due soon or in the active sprint, including assignees when available.

Do not invent status, impact, owners, or dates. If a data point is unavailable, label it as unavailable. If project access or Jira search fails, do not create a misleading report; explain the access or query issue instead. Include Jira issue links for specific items when available.

Write a concise leadership summary followed by team-level detail in Markdown, using the structure in [STATUS_REPORT_TEMPLATE.md](../../STATUS_REPORT_TEMPLATE.md) and adding a delivery-metrics section. Set overall status to Green, Amber, or Red only when the evidence supports it; otherwise use Unknown and explain why.

Save the draft as `work/status-YYYY-MM-DD.md`, using the reporting Monday date in the filename. Do not create or update Jira issues, Confluence pages, or send messages. If the dated output file already exists, ask before overwriting it.