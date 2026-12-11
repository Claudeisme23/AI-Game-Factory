# Unity 2D Template

This folder defines the Unity 2D starter template requirements. It is not yet a complete Unity project.

## Planned baseline

- Exact Unity 6.3 LTS editor revision pinned in `ProjectSettings/ProjectVersion.txt`.
- 2D Renderer or the simplest appropriate 2D rendering setup.
- Input System package with documented touch and editor controls.
- Sample gameplay scene with a complete, minimal gameplay loop.
- Basic UI, pause/resume, settings, and save/load example.
- Edit Mode tests for pure game logic and Play Mode smoke tests.
- Android and iOS build profiles, added only after the starter project is validated.

## Acceptance criteria

A fresh clone must open with the pinned editor, compile without errors, run the sample scene, pass its tests, and produce an Android development build. iOS export must be validated on macOS with Xcode.
