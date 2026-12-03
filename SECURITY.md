# Security Policy

## Supported versions

Security fixes are applied to the latest version on the default branch. This project is currently experimental and does not provide production service-level guarantees.

## Reporting a vulnerability

Please do not publish secrets, API keys, personal data, or exploit details in a public issue. Use GitHub's private vulnerability reporting feature if it is enabled for this repository. Otherwise, contact the repository owner privately through GitHub.

## Secret handling

- Store provider keys in environment variables or a local `.env` file.
- Never commit `.env` or paste secrets into issues, pull requests, or logs.
- Rotate any key that may have been exposed.
- The initial CLI does not persist prompts or responses to disk by design.
