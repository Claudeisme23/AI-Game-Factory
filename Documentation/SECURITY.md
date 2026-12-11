# Security and Secrets

- Keep credentials out of source, issues, pull request diffs, and logs.
- Store CI credentials in GitHub Actions secrets or an approved secret manager.
- Use least-privilege tokens and rotate credentials if exposure is suspected.
- Keep Android keystores and passwords, Apple signing certificates, provisioning profiles, API keys, and service credentials out of Git.
- Do not commit real user data, private crash dumps, or personal device identifiers.
- Review third-party packages, SDKs, licenses, and permissions before adoption.
- Require explicit human approval before enabling paid services, uploading builds to stores, or distributing signed production artifacts.
