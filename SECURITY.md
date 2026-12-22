# Security

Sonus X is intended to operate locally. Treat its network configuration and future OTA interface as sensitive.

## Reporting

If a private vulnerability reporting option is enabled under this repository's Security tab, use it for reports containing security-sensitive details. Otherwise open an issue requesting a private contact channel without posting credentials, exploit details or personal information.

## Development precautions

- Never commit Wi-Fi passwords, OTA secrets, authentication tokens or private network configuration.
- Do not expose a prototype management interface directly to the internet.
- When a credential has been committed, revoke or rotate it immediately; deleting the file from a later commit does not erase Git history.
- Do not attach real credentials or raw configuration dumps to public issues.

The project is currently a prototype; no security support or production readiness is claimed.
