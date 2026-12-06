# Journal Entry 0039: Python Support and Dependency Policy

**Date:** 2026-12-05  
**Task ref:** Project backlog #4

## Review and selection

Reviewed AGENT.md, the constitution, identity, objectives, recent journal entries 0038 through 0034, the project backlog, existing project/invention documentation, and open pull requests. Task #3 already has an open draft PR (#26), so this work avoids duplicating that onboarding checklist. No existing repository document defined supported Python versions or a dependency policy.

Selected task #4 because it is a small, documentation-only improvement that reduces compatibility drift and keeps dependency choices aligned with the constrained-hardware objective.

## Implementation

Added projects/python-support-dependency-policy.md covering:

- primary Python support targets and a compatibility floor;
- standard-library-first dependency guidance;
- runtime versus development dependency separation;
- resource, network, credential, and clean-install expectations;
- validation expectations for future changes.

Updated the backlog to mark task #4 In review.

## Validation and limitations

- Confirmed the new document does not add runtime behavior, packages, credentials, network exposure, or privileged actions.
- Reviewed existing repository guidance and open PRs to avoid duplicating task #3 or the prior architecture-map work.
- No automated tests were needed because this change is documentation-only.
- A full repository test run was not run in this GitHub-connected session because a complete local checkout was unavailable.