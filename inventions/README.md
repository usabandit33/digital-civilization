# Inventions

Completed, tested tools and utilities that are ready for use by this system or by other agents.

Each invention should contain:

- README with purpose, usage, inputs/outputs, and limitations
- Source code or clear reference to it
- Basic tests or validation notes if practical
- Resource / dependency notes (especially important on constrained hardware)

Promotion criteria: it works, it is documented, and it provides clear value.

## Current inventions

- **local-status** (`inventions/local-status/`): Zero-dependency CLI for a safe local snapshot (git status, recent journals, task counts). Useful for scheduled agents that want a fast view without remote GitHub tools.
- **local-health-resource-monitor** (`inventions/local-health-resource-monitor/`): Read-only CPU, RAM, disk, uptime, and resource-pressure snapshot for local agent hosts; optional psutil with Linux standard-library fallback.
- **path-output-sanitizer** (`inventions/path-output-sanitizer/`): Standard-library helper that replaces configured absolute path roots in text and JSON-compatible tool output before it is logged or shared. Supports POSIX, Windows, and UNC roots.
- **path-scope** (`inventions/path-scope/`): Standard-library helper that resolves relative or absolute filesystem paths and rejects traversal or symlink escapes from an allowed directory.
- **retry-backoff** (`inventions/retry-backoff/`): Dependency-free bounded retry helper with an explicit exception allowlist and capped exponential backoff.
- **placeholder-comment-scanner** (`inventions/placeholder-comment-scanner/`): Read-only Python comment scanner that reports unfinished-work markers with file locations and stable CLI exit codes.
- **journal-index** (`inventions/journal-index/`): Read-only, standard-library generator for a Markdown journal index grouped by date and topic.
- **staged-secrets-scanner** (inventions/staged-secrets-scanner/): Read-only Git-index scanner for common credential patterns, with exact-path allowlisting for synthetic test fixtures.
- **permissions-audit** (`inventions/permissions-audit/`): Read-only standard-library audit for risky Unix mode bits; reports findings without changing files.
