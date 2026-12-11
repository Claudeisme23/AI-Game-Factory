# Roadmap

## Stage 1 — Foundation

- [x] Establish repository mission and engine policy.
- [x] Define AI agent operating instructions.
- [x] Define contribution and review workflow.
- [x] Add Unity-friendly Git ignore and attributes.
- [ ] Add validated Unity 2D and 3D starter projects.
- [ ] Add initial repository CI checks.

## Stage 2 — Reusable systems

Build and test reusable components independently before adopting them in game projects:
- Save/load abstraction with versioning and migration.
- Settings and input configuration.
- Audio service.
- UI navigation and screen lifecycle.
- Localization conventions.
- Analytics abstraction with privacy-conscious opt-in.

## Stage 3 — Automation

- Unity editor/version setup in CI.
- Edit Mode and Play Mode test execution.
- Android development build workflow.
- iOS Xcode project build workflow on macOS.
- Artifact retention and release notes.
- Pull request status checks and branch protection guidance.

## Stage 4 — Factory proof

Create two small reference projects:
- A compact 2D game demonstrating input, UI, save/load, and a complete gameplay loop.
- A compact 3D mobile game demonstrating camera, controls, performance settings, and scene transitions.

Measure whether a new project can be created from the templates and validated without manual reconstruction.

## Stage 5 — Production readiness

- Mobile profiling and device matrix.
- Store configuration and privacy review.
- Optional ads, purchases, analytics, and remote configuration integrations.
- Signing and release automation with protected credentials.
- Versioned factory templates and migration policy.

## Exit criteria

A stage is complete only when its deliverables exist in the repository and the documented validation has actually passed. A checklist item is not complete merely because a plan or placeholder exists.
