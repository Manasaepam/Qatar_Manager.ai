# Tool Name

`tools/Requirementclassification.py`

# Purpose

Organizes supplied project and requirement details into a contextual Markdown user story, grouping acceptance criteria by deterministic keyword categories.

# When to Use

Use when the user provides a project title, user story title, acceptance criteria, and priority and wants a structured story document.

# Input Requirements

- `--project-title`: required project or product title.
- `--user-story-title`: required story title.
- `--acceptance-criteria`: required; repeat the flag for multiple criteria or supply multiline text.
- `--priority`: required priority label, preserved as supplied.
- `--additional-information`: optional context.
- `--output`: optional file path for the generated Markdown; without it, output goes to standard output.

# How to Execute

Run `python tools/Requirementclassification.py --project-title "<project>" --user-story-title "<story>" --acceptance-criteria "<criterion 1>" --acceptance-criteria "<criterion 2>" --priority "<priority>" --additional-information "<context>" --output user-story.md` and replace the placeholders with supplied information. Omit optional flags when they are not needed.

# Expected Output

The script produces Markdown with the project title, story title, priority, context, acceptance criteria grouped under concern categories, and a count summary. Without `--output`, it prints the Markdown; with `--output`, it writes the file in UTF-8.

# Error Handling

The CLI rejects missing required arguments, empty project or story titles, empty priority, and missing acceptance criteria. For invalid inputs or an output-file error, report the CLI message and request corrected input or a writable path.

# Constraints

Classification is keyword-based and deterministic; it does not use an AI model, infer a persona, invent acceptance criteria, or guarantee semantic interpretation. Preserve the supplied criterion wording and explain that categories are heuristic when relevant.
