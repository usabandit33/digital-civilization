# Journal Entry 0039: New-Agent Onboarding Checklist

## Date

2026-12-04

## Selected task

Backlog task #3: add a new-agent onboarding checklist with expected commands and success signals.

## Why this task

The repository already has strong orientation documents and a project map, but the startup procedure was spread across several files. A single checklist reduces repeated discovery work and makes the required safety gates explicit for future agents.

## Scope

- Add one documentation-only checklist under `projects/`.
- Include repository survey, safe task selection, branch discipline, validation, and review submission.
- Include lightweight command examples that work on the target Linux laptop when available.
- Do not add dependencies, network exposure, credentials, privileged actions, or runtime behavior.

## Validation plan

- Verify the checklist links to existing repository concepts and paths.
- Run `git diff --check` in a local checkout if available.
- Review the diff for unrelated changes and unsafe instructions.

## Result

Implemented on a feature branch for human review. No merge, deployment, publication, or privileged action was performed.
