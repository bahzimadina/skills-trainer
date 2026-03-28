<!--
Sync Impact Report:

- Version change: 1.0.0 → 2.0.0
- List of modified principles:
    - Replaced "Arsitek Konten Edukasi" principles with "Skills AI Agent" development principles.
    - Added I. Code Excellence & Modularity (Code Quality)
    - Added II. Rigorous Testing & Reliability (Testing Standards)
    - Added III. Seamless & Predictable UX (UX Consistency)
    - Added IV. High-Performance & Scalability (Performance Requirements)
- Added sections:
    - Development Workflow
- Removed sections:
    - Training Content Architect specific sections (Pedagogi, NotebookLM focus).
- Templates requiring updates:
    - ✅ .specify/templates/plan-template.md
    - ✅ .specify/templates/spec-template.md
    - ✅ .specify/templates/tasks-template.md
- Follow-up TODOs:
    - None
-->
# Skills AI Agent Constitution

## Core Principles

### I. Code Excellence & Modularity
**Standards**: All code MUST adhere to strict modular design patterns. Functions must be small, single-purpose, and follow SOLID principles.
**Rational**: To ensure the agent can be extended with new skills without breaking existing functionality and to facilitate easier debugging and maintenance.

### II. Rigorous Testing & Reliability
**Standards**: TDD is mandatory for all core logic. Minimum 90% unit test coverage is required for new features. Integration tests MUST verify all inter-skill communication.
**Rational**: AI agents operate in complex environments; reliability is non-negotiable to prevent unpredictable behavior.

### III. Seamless & Predictable UX
**Standards**: Every agent response MUST follow a consistent structure. Feedback loops (loading states, execution progress) MUST be clear and immediate. UI components MUST be reused from the standard toolkit.
**Rational**: Users need to trust the agent; consistency in interaction and feedback builds that trust and reduces learning curves.

### IV. High-Performance & Scalability
**Standards**: Latency for initial response MUST be under 500ms. Computationally heavy tasks MUST be offloaded to background workers. Memory usage MUST be profiled and optimized for high-concurrency environments.
**Rational**: Speed is a feature. A slow agent is an unusable agent. Scalability ensures growth without performance degradation.

### V. Security & Safety First
**Standards**: All data access MUST be scoped and authenticated. Secrets MUST NEVER be committed or logged. User input MUST be sanitized to prevent injection attacks.
**Rational**: AI agents have significant reach; security failures can have systemic consequences.

## Development Workflow

### Code Review & Quality Gates
Every PR MUST pass automated linting, type checking, and test suites. Reviewers MUST focus on architectural alignment and adherence to these principles.

### Documentation Requirements
All skills and APIs MUST be documented with clear input/output schemas and usage examples.

## Governance
This constitution is the supreme source of truth for project standards and guiding principles. It supersedes all other practices and documentation. All development, reviews, and decisions must align with the principles outlined herein. Amendments require a documented proposal, review by stakeholders, and a clear migration plan for any affected components.

**Version**: 2.0.0 | **Ratified**: 2026-03-28 | **Last Amended**: 2026-03-28
