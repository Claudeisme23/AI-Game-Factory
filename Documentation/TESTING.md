# Testing and Validation Policy

## Test layers

1. **Static checks:** formatting, repository hygiene, secret detection, and configuration validation.
2. **Unit tests:** isolated game logic and services.
3. **Integration tests:** interactions between systems, persistence, and scene/service wiring.
4. **Engine validation:** Unity import/compilation and test runner; or Godot headless project validation and tests.
5. **Build validation:** target-specific development build.
6. **Device validation:** install, launch, lifecycle, touch, performance, memory, and platform-specific behavior.

## Evidence rules

Every report must distinguish:
- Passed: command executed and exit/result verified.
- Failed: command executed and produced a failure.
- Not run: unavailable toolchain, credentials, runner, or device.
- Blocked: a prerequisite prevents execution.

Never describe a project as tested on Android or iOS merely because a desktop editor test passed.

## Mobile smoke-test checklist

- Fresh install and first launch.
- Relaunch after force close.
- Background and resume.
- Rotation/orientation behavior where supported.
- Touch targets and safe areas.
- Audio interruption and focus changes.
- Save/load across app restarts.
- Low-memory and low-battery behavior.
- Network loss and recovery when online features exist.
- Performance on at least one lower-spec target device.
