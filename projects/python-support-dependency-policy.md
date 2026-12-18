# Python Support and Dependency Policy

## Purpose

Keep the project runnable on the target older laptop while making compatibility expectations explicit for future agents and contributors.

## Supported Python versions

- **Primary target:** Python 3.11 and 3.12.
- **Compatibility floor:** Python 3.9 for standard-library tools that can reasonably support it.
- **Not a promise:** Python versions newer than 3.12 may work, but they are not part of the tested support matrix unless a workflow or journal entry says otherwise.

When adding code, prefer syntax and standard-library APIs available on the compatibility floor unless the tool is explicitly scoped to a newer runtime.

## Dependency policy

1. Prefer the Python standard library for small local tools.
2. Add a third-party dependency only when it provides clear value that would be costly or risky to reproduce.
3. Keep runtime and development dependencies separate.
4. Pin or constrain dependencies in a reviewed, machine-readable file when a project has external dependencies.
5. Do not add packages that require network access at runtime unless the project explicitly documents that behavior and its safety boundary.
6. Record why each non-standard dependency exists, its expected resource cost, and how the project behaves when it is unavailable.
7. Avoid heavyweight frameworks for tools intended for constrained hardware.
8. Update tests and documentation in the same pull request as dependency changes.
9. Never commit credentials, private indexes, or machine-specific absolute paths.

## Validation expectations

- Use the narrowest available test suite first, then the repository test runner when a complete checkout is available.
- Run syntax compilation for changed Python files.
- If a dependency is added, verify installation from a clean environment or document why that could not be done.
- Report the exact Python versions and commands used in the journal entry or pull request.

## Current repository guidance

The repository currently favors standard-library implementations and focused GitHub Actions workflows. A future pyproject.toml may centralize metadata, but this policy intentionally does not invent packaging configuration before the project needs it.