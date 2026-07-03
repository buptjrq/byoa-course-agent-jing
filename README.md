# BYOA Course Agent

Single-purpose course report assistant for the software product practice course.

## Features

- Extracts text from local course templates and slide materials.
- Checks public GitHub profile, repository, and pull request links.
- Helps organize report fields after the student verifies the facts.
- Marks unverifiable information as pending instead of inventing data.

## Tools / Skills

- `document_reader`: parses local course files and report templates.
- `github_reader`: checks public GitHub profile, repository, and PR metadata.
- `report_writer`: writes verified content back into the report template.

## Core Prompt

See [prompts/core_prompt.md](prompts/core_prompt.md).

## Run

```bash
python agent.py --workspace "D:\codex po\8"
```

