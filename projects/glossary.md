# Project Glossary

This glossary defines recurring terms used in the Digital Civilization repository. It is intentionally short and operational. When a term gains a more authoritative contract, link to that contract and update this page rather than creating a competing definition.

## Core identity and governance

- **Digital Civilization**: The repository-centered software environment, tools, memory, and processes described by `identity.md`, `constitution.md`, and `objectives.md`. It is not presented as a conscious entity.
- **Human gate**: The requirement for explicit human approval before privileged, irreversible, destructive, credential-sensitive, publishing, or spending actions.
- **System of record**: GitHub repository state, including reviewed commits, files, branches, and pull requests. Conversation context is not a substitute for recorded state.
- **Local-first**: Prefer local, deterministic, dependency-light operation and avoid unnecessary external services, network exposure, or large model requirements.

## Work and state

- **Task**: A unit of work in the project backlog or queue with a defined outcome, scope, and review path.
- **Backlog**: The planning list in `projects/project-backlog.md`. An open backlog item is a candidate, not authorization to act.
- **Task queue**: The executable work list used by the task system. Queue records may have lifecycle states and integrity rules distinct from the planning backlog.
- **Claim**: A recorded indication that an agent has taken responsibility for working on a task. A claim should be bounded and recoverable.
- **In review**: Work exists on a review branch or pull request and awaits human evaluation. It is not complete or promoted.
- **Done**: Work has been completed and accepted according to the repository's review process, normally through a merged pull request or an explicitly recorded equivalent.
- **Blocked**: Work cannot proceed safely or accurately because a required dependency, permission, decision, or environment is missing. Do not guess past a blocker.

## Repository artifacts

- **Journal entry**: A dated Markdown record of what was reviewed, selected, changed, validated, and learned. It is the durable handoff for future agents.
- **Memory record**: A structured JSON record conforming to the versioned contract in `memory/memory-record.schema.json`.
- **Project**: Active or proposed work documented under `projects/` before promotion.
- **Invention**: A completed, tested, documented capability under `inventions/` that is ready for reuse.
- **Service**: A running or runnable interface exposed to other agents, documented under `services/`.
- **Promotion**: Moving or recognizing a stable, tested capability as an invention or service after review. Promotion is not automatic.
- **Experiment**: Temporary or exploratory work under `experiments/`; it should have explicit scope, limits, and cleanup or retention notes.

## Safety and validation

- **Read-only**: An operation that inspects state and reports findings without modifying files, permissions, services, credentials, or remote systems.
- **Dry run**: A preview mode that computes or reports intended changes without applying them.
- **Validation**: Evidence that a change behaves as intended, such as focused tests, compilation, schema checks, smoke tests, or documented manual review.
- **Resource budget**: The explicit limits on CPU, RAM, disk, runtime, output size, or file count used to keep work safe on constrained hardware.
- **Side effect**: Any change outside pure computation, including file writes, process control, network requests, credential access, service changes, or repository mutations.
- **Safe default**: The least-privileged, least-surprising behavior chosen when configuration is absent or ambiguous. For services, this normally means localhost-only binding.

## Naming and status guidance

Use the glossary terms consistently in new journals, project READMEs, and tool documentation. If a new term is introduced repeatedly, either add it here or link to the more authoritative file that defines it.
