# AI Game Factory Architecture

## Goals

- Reuse proven workflows across independent game repositories.
- Keep game-specific design and code isolated.
- Make agent work auditable through branches, commits, pull requests, and test reports.
- Support Android and iOS from a shared project where the selected engine allows it.

## Repository roles

### Factory repository

This repository owns:
- Agent operating instructions and contribution standards.
- Starter template specifications and eventually validated template projects.
- Shared-system contracts and reusable packages.
- CI workflows and build/test scripts.
- Documentation and release checklists.

### Game repositories

Each game has its own repository and owns:
- Game design documents and acceptance criteria.
- Engine project and pinned engine version.
- Game-specific art, audio, scenes, code, and configuration.
- Tests, build configuration, store metadata, and release history.

A game repository may consume factory components through copied templates, Git submodules, Unity packages, or versioned releases. Choose the simplest option per component and document the dependency.

## Engine policy

### Unity

Unity 6.3 LTS (6000.3.x) is the default for new Unity templates at the time this foundation was created. Each project must pin an exact editor revision in `ProjectSettings/ProjectVersion.txt`; do not rely on a floating version label in CI.

Use URP as the default renderer for new 3D mobile projects. Select Built-in or a different pipeline only when project constraints justify it.

### Godot

Godot 4 is an optional engine for selected projects. It is not mixed into Unity project folders. Each Godot project pins its exact engine version and export templates.

## Agent execution model

1. **Planner:** translates a brief into requirements, acceptance criteria, dependencies, and tasks.
2. **Implementer:** changes code/assets on a feature branch.
3. **Validator:** runs static checks, tests, and build checks.
4. **Reviewer:** inspects the diff, test evidence, architecture, and security.
5. **Human owner:** approves scope changes, merges, credentials, store submissions, and releases.

These are responsibilities, not a requirement to operate four separate AI products. One agent can perform multiple roles while keeping the handoffs explicit.

## Quality gates

- Repository hygiene and secret scanning.
- Engine version and package-lock consistency.
- Compilation/import validation.
- Unit and integration tests.
- Platform-specific build validation.
- Device testing for touch, lifecycle, performance, memory, and store compliance.
- Human review before release.

## Build environments

- Android builds can run on supported Linux or Windows runners with the matching Unity editor modules and Android toolchain.
- iOS builds require macOS and Xcode.
- Signing credentials are stored as protected CI secrets and are only introduced when a project is ready for signed release builds.
- A successful CI build is not a substitute for real-device testing.

## Non-goals

The factory does not promise that an AI can independently create polished art, tune gameplay feel, guarantee store approval, or verify behavior on hardware without access to the relevant devices and services.
