# AI Game Factory

Reusable AI-assisted development infrastructure for building, testing, and preparing cross-platform games.

## Mission

Create a repeatable workflow in which an AI agent can understand a game brief, plan changes, implement features, validate the project, and produce traceable builds—while keeping a human in control of design decisions, reviews, credentials, and releases.

## Current standards

- **Primary engine:** Unity 6.3 LTS (6000.3.x), unless a project decision explicitly selects another supported version.
- **Primary language:** C#.
- **Rendering:** Universal Render Pipeline (URP) as the default 3D starting point; choose the simplest suitable renderer for each project.
- **Platforms:** Android and iOS.
- **Version control:** GitHub, with Git LFS for large binary assets.
- **Automation:** GitHub Actions, Unity command-line tooling, and Unity Test Framework.
- **Secondary engine:** Godot 4 for deliberately selected lightweight or experimental projects. Godot projects remain separate from Unity templates.

## Repository map

| Path | Purpose |
| --- | --- |
| `AI_INSTRUCTIONS.md` | Operating contract for AI coding agents |
| `CONTRIBUTING.md` | Human and agent contribution workflow |
| `Documentation/` | Architecture, standards, testing, and release guidance |
| `Templates/Unity-2D/` | Unity 2D starter template specification |
| `Templates/Unity-3D/` | Unity 3D starter template specification |
| `Templates/Godot-Experimental/` | Optional Godot starter guidance |
| `Shared-Systems/` | Reusable, engine-specific system specifications |
| `Automation/` | Build, test, and validation scripts |
| `.github/workflows/` | Repository automation |

## Development status

**Stage 1 — Foundation:** in progress.

The initial repository establishes conventions and agent instructions. It is not yet a playable game template and does not yet generate Android or iOS builds. Those capabilities will be added and verified in later stages.

## Working principles

1. Inspect before modifying.
2. Prefer small, reviewable changes.
3. Keep projects reproducible and engine versions explicit.
4. Test changes and report the exact commands and results.
5. Never claim a build or device test succeeded unless it actually ran.
6. Keep secrets and signing credentials out of Git.
7. Require human approval for releases, purchases, external services, and destructive operations.

See [the roadmap](Documentation/ROADMAP.md) and [the architecture](Documentation/ARCHITECTURE.md).
