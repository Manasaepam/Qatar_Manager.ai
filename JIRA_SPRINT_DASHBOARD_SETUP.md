# Jira Sprint Dashboard Setup

## Agreed Scope

- Project: `EPMCDMETST`, across its boards
- Audience: project team
- Progress: issue completion and story points
- Sprint range: active sprint plus the last three completed sprints
- Risk indicators: blockers and sprint scope changes
- Blocker definition: status `Blocked` or the `Impediment` flag

## Create the Dashboard

1. In Jira, open **Dashboards** and choose **Create dashboard**.
2. Name it `EPMCDMETST Sprint Progress`.
3. Share it with the Jira project/team group for `EPMCDMETST`; do not make it public.
4. Add the gadgets below. For gadgets that require a board, add one per relevant board.

## Saved Filters

**Active sprint work**

```jql
project = EPMCDMETST AND sprint in openSprints() ORDER BY Rank ASC
```

**Active sprint blockers**

```jql
project = EPMCDMETST AND sprint in openSprints() AND (status = Blocked OR Flagged = Impediment)
```

Save each filter with a clear name and share it with the same project/team group. Confirm the blocker query in Jira; some projects use a custom status or flag field.

## Suggested Layout

- **Sprint Health**: one per board with an active sprint; shows sprint progress and scope changes where supported.
- **Sprint Burndown**: one per active board; use story points if the board estimates consistently, otherwise use issue count.
- **Filter Results**: use the blockers filter and show issue key, summary, assignee, priority, and status.
- **Two Dimensional Filter Statistics**: use the active sprint filter, grouped by status and assignee.
- **Sprint history**: open each board's Sprint Report and review its last three completed sprints. Jira's Sprint Reports are board-specific, so verify the relevant three sprints on every board rather than assuming one project-wide history.

## Scope-Change Tracking

Use each board's Sprint Report to inspect issues added to or removed from a sprint after it started. A simple project-level JQL filter may not reliably capture both sides of scope change across multiple boards.

## Access Note

Direct dashboard creation was not available through the current Atlassian MCP tools, and the MCP connection returned an authentication error during project inspection. The setup above is therefore not verified against the live board names, custom fields, or permissions. Reconnect the Atlassian MCP in VS Code before relying on live Jira data; do not share an API token in chat.