# Automation

Automation scripts must be deterministic, documented, and safe to run locally and in CI.

Planned capabilities:
- Repository validation.
- Unity editor setup and version verification.
- Unity compilation and test execution.
- Android development builds.
- iOS Xcode project builds on macOS.
- Artifact naming, retention, and release metadata.

Do not store signing credentials in scripts or repository files. Read secrets from protected environment variables or the CI secret store only when a release workflow is explicitly configured.
