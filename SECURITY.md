# Security Policy

## Supported Versions

| Version | Supported          |
| ------- | ------------------ |
| 2.0.x   | :white_check_mark: |
| < 2.0   | :x:                |

## Reporting a Vulnerability

We take the security of Lumina AI seriously. If you discover a security vulnerability, please follow these steps:

### 🚨 DO NOT open a public issue for security vulnerabilities

### Report Via Email

Email us at: **security@lumina-ai.org** (placeholder - update with actual email)

Include the following information:

1. **Description** of the vulnerability
2. **Steps to reproduce** the issue
3. **Potential impact** assessment
4. **Suggested fix** (if you have one)
5. **Your contact information** for follow-up

### Response Timeline

- **Initial Response**: Within 48 hours
- **Vulnerability Assessment**: Within 7 days
- **Patch Release**: Within 30 days (depending on severity)
- **Public Disclosure**: After fix is released and users have had time to update

### Severity Classification

| Severity | Response Time | Fix Timeline |
|----------|---------------|--------------|
| Critical | 24 hours      | 7 days       |
| High     | 48 hours      | 14 days      |
| Medium   | 72 hours      | 30 days      |
| Low      | 1 week        | 60 days      |

## Security Best Practices for Users

### API Keys

- **Never** commit API keys to version control
- Use environment variables or `.env` files
- Rotate API keys regularly
- Use separate keys for development and production

### Data Privacy

- Student data is stored locally (SQLite)
- No data is sent to third parties except LLM providers
- Implement proper access controls in production
- Encrypt database files at rest

### Production Deployment

When deploying Lumina AI in production:

1. **Use HTTPS** - Enable SSL/TLS certificates
2. **Enable Authentication** - Implement user authentication layer
3. **Rate Limiting** - Configure appropriate rate limits
4. **Input Validation** - All inputs are validated, but add additional validation at API gateway level
5. **Logging** - Monitor logs for suspicious activity
6. **Regular Updates** - Keep dependencies updated with security patches

### Database Security

- Restrict database file permissions
- Backup databases regularly
- Use strong file permissions (600 or 640)
- Consider migrating to PostgreSQL for production

## Known Security Measures

### Implemented

✅ Pydantic validation for all inputs
✅ SQL injection protection (parameterized queries)
✅ CORS configuration with explicit origins
✅ Environment variable management
✅ Non-root Docker container user
✅ Structured logging for audit trails

### Planned

🔄 API key authentication for endpoints
🔄 Role-based access control (RBAC)
🔄 Data encryption at rest
🔄 Automated security scanning in CI/CD
🔄 Penetration testing framework

## Bug Bounty Program

We do not currently have a bug bounty program. However, we acknowledge and credit all security researchers who responsibly disclose vulnerabilities.

## Acknowledgments

Thank you to all security researchers who have helped make Lumina AI more secure.

---

**Last Updated**: April 2026
