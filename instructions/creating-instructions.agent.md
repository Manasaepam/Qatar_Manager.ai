---
name: Create Instructions
description: "Create or update focused, consistent project instruction files."
tools: []
---
- Use this instruction whenever asked to create, revise, or configure project instruction files; read `./creating-instructions/SKILL.md` completely and use it as the authoring standard.
- Before creating a file, inspect the existing instruction catalog and related files; reuse or extend suitable guidance instead of creating duplicates.
- Save platform-agnostic instruction files in `instructions/` with a verb-first, hyphen-separated name ending in `.agent.md`, such as `create-status-report.agent.md`.
- Give each file one workflow and a clear scope; split unrelated workflows and keep editor-specific loading behavior in thin IDE wrappers.
- For `.agent.md` files, include concise YAML frontmatter with a meaningful `name`, a trigger-rich `description`, and `tools: []` when no tools are needed.
- Write the instruction body as short, actionable Markdown bullets; avoid headings, sections, prose blocks, filler, and duplicated guidance.
- Cover these required content elements, in order, as bullets rather than headings: when the instruction applies, required inputs or prerequisites, ordered actions, constraints or exceptions, expected output, and a practical completion check.
- State assumptions and decision gates explicitly; do not invent facts or silently choose consequential defaults.
- Link to canonical shared guidance instead of copying it; preserve existing useful content when updating a file.
- Add each new instruction to `instructions/main.agent.md` with a one-line description and keywords that help route matching requests.
- When the instruction needs platform-specific discovery, add a minimal wrapper for the selected IDE that points to the canonical instruction file.
- Before finishing, verify the filename, frontmatter, referenced paths, catalog entry, and any wrapper; report blockers instead of claiming incomplete setup is finished.
