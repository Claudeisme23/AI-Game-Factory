# Shared Systems

Reusable systems must be designed, tested, and versioned before being copied into production games.

Planned candidates:
- Save/load and save migration.
- Settings and input configuration.
- Audio service.
- UI navigation and screen lifecycle.
- Localization.
- Analytics abstraction.

Each system should include its purpose, public API, dependencies, supported engine versions, setup instructions, tests, and a small usage example. Avoid coupling game-specific rules to shared infrastructure.
