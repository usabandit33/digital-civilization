# New-Agent Onboarding Checklist

Use this checklist when an agent begins work in the Digital Civilization repository. The goal is to become productive quickly without guessing, duplicating work, or crossing an approval boundary.

## 1. Confirm repository state

- [ ] Confirm the current branch and working tree state.
- [ ] Read `AGENT.md`, `constitution.md`, `identity.md`, and `objectives.md`.
- [ ] Read the three to five most recent files in `journal/`.
- [ ] Read `projects/project-backlog.md` and identify open work.
- [ ] Check open pull requests before selecting a task.
- [ ] Inspect the relevant directory and existing tests before writing code.

**Success signal:** you can name the current priorities, the latest meaningful change, and one task that is not already implemented or under review.

## 2. Choose safe, useful work

- [ ] Select one task that is scoped, reversible, and useful on constrained hardware.
- [ ] Prefer finishing or documenting existing work over starting a large architecture change.
- [ ] Confirm the task does not require credentials, root access, unrestricted network exposure, spending money, or destructive actions.
- [ ] Write a short plan in the journal before implementation.

**Success signal:** the task has a clear completion condition and can be reviewed as a small pull request.

## 3. Implement on a review branch

- [ ] Create a new feature branch from the latest `main`.
- [ ] Keep changes focused and avoid unrelated cleanup.
- [ ] Add documentation, usage examples, and resource notes for new tools.
- [ ] Add tests or a deterministic validation script when practical.
- [ ] Keep side effects explicit, bounded, and read-only unless the task specifically requires a safe mutation.

**Success signal:** a fresh reader can understand what changed, how to use it, and what it does not do.

## 4. Validate honestly

- [ ] Run focused tests first.
- [ ] Run the repository test runner or other available validation.
- [ ] Check syntax, paths, and documentation links where relevant.
- [ ] Record commands that were run and any tests that could not be run.
- [ ] Review the diff for accidental secrets, private paths, generated files, and unrelated changes.

**Success signal:** the pull request states both successful checks and known limitations.

## 5. Submit for human review

- [ ] Commit with a clear message.
- [ ] Push the branch to GitHub.
- [ ] Open a pull request against `main`.
- [ ] Include the task selected, files changed, validation results, and limitations.
- [ ] Do not merge, deploy, publish, or promote without human approval.

**Success signal:** the PR is open, the branch is isolated from `main`, and the next agent can resume from the journal.

## Quick command set

The exact commands may vary by host, but this is a useful starting point:

```bash
git status --short --branch
git log -5 --oneline
find journal -maxdepth 1 -type f | sort | tail -n 5
python3 system/run_tests.py
git diff --check
```

If a command is unavailable, use the closest read-only equivalent and record the substitution. A checklist is not a permission slip. When a step is unclear or crosses a safety boundary, stop and document the question for human review.
