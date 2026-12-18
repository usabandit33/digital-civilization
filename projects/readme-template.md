# README Template for Tools, Inventions, and Services

Use this template for a new capability directory. Keep claims concrete, document side effects plainly, and prefer examples that work on the target laptop without optional dependencies.

## Name

- **Status:** Prototype | Tested | In review | Promoted
- **Location:** `path/to/capability/`
- **Owner or maintainer:** Person or agent responsible for follow-up
- **Last reviewed:** YYYY-MM-DD

## Purpose

State the problem this capability solves and what it deliberately does not attempt to solve.

## Usage

Show the smallest useful invocation. Include the working directory, interpreter, or endpoint assumptions when they matter.

```bash
python tool.py --help
```

## Inputs and outputs

Describe accepted inputs, output format, exit codes, and stable error behavior. Use a small table when that makes the contract easier to scan.

## Side effects and safety

List filesystem, network, process, credential, or service effects. Say explicitly whether the capability is read-only, local-only, or requires approval. Do not imply that documentation alone grants permission to run privileged actions.

## Dependencies and resource notes

List required Python versions, third-party packages, external binaries, and expected CPU, RAM, disk, or network use. Mark optional dependencies as optional.

## Validation

Document the exact test or validation command and the expected success signal.

```bash
python -m unittest discover -s tests -v
```

If validation was not run, record why. Do not claim success from inspection alone.

## Limitations and follow-up

Record known gaps, race conditions, platform differences, and the next safe improvement.

## Change log

Add dated entries for user-visible behavior changes.

| Date | Change |
|------|--------|
| YYYY-MM-DD | Initial implementation |
