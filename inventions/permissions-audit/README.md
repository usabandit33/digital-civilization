# Permissions Audit

A read-only, standard-library Python utility that reports filesystem modes that deserve review. It does not chmod, delete, follow symlinks, or change repository state.

## Usage

From the repository root:

    python inventions/permissions-audit/permissions_audit.py .
    python inventions/permissions-audit/permissions_audit.py . --json
    python inventions/permissions-audit/permissions_audit.py . --max-depth 2 --exclude node_modules

Exit code is 0 when no risky modes or scan errors are found, otherwise 1.

## Findings

Reports world-writable, group-writable, setuid, setgid, and sticky-bit modes. Symlinks are not traversed or reported. .git and __pycache__ are excluded by default. Use --exclude to add directory names. --max-depth limits relative depth.

## Limitations and safety

This is a review aid, not proof that permissions are safe. It reports mode bits only and does not evaluate ACLs, ownership, extended attributes, mount options, containers, or Windows ACLs. It is read-only and uses only the Python standard library.
