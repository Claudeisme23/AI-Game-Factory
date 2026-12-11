# Unity 3D Template

This folder defines the Unity 3D starter template requirements. It is not yet a complete Unity project.

## Planned baseline

- Exact Unity 6.3 LTS editor revision pinned in `ProjectSettings/ProjectVersion.txt`.
- Universal Render Pipeline (URP), configured for mobile.
- Input System with touch controls and editor testing controls.
- Mobile-friendly camera and sample character/controller.
- Basic lighting, quality tiers, and a small representative scene.
- Basic UI, pause/resume, settings, and save/load example.
- Edit Mode and Play Mode tests.
- Android and iOS build profiles, added only after the starter project is validated.

## Acceptance criteria

A fresh clone must open with the pinned editor, compile without errors, run the sample scene, pass its tests, and produce an Android development build. iOS export must be validated on macOS with Xcode. Performance must be profiled on a real mobile device before production use.
