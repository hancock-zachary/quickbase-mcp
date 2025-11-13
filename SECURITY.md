# Security Policy

## Reporting a Vulnerability

We take the security of quickbase-mcp seriously. If you discover a security vulnerability, please follow these steps:

### Where to Report

**Do NOT open a public GitHub issue for security vulnerabilities.**

Instead, please report security issues via one of the following methods:
- Email: zhancock@tfgnet.com
- Direct message to the repository maintainer: Zachary Hancock
- Through your organization's internal security reporting channel

### What to Include

When reporting a vulnerability, please include:
- A description of the vulnerability
- Steps to reproduce the issue
- Potential impact of the vulnerability
- Any suggested fixes (if available)
- Your contact information for follow-up

### What to Expect

- **Initial Response**: You can expect an initial response within 2-3 business days acknowledging receipt of your report
- **Updates**: We will provide updates on the vulnerability assessment every 5-7 business days
- **Resolution Timeline**: We aim to address critical vulnerabilities within 30 days of confirmation
- **Disclosure**: We follow responsible disclosure practices and will coordinate with you on public disclosure timing

### If Accepted

- We will work on a fix and keep you informed of progress
- You will be credited in the security advisory (unless you prefer to remain anonymous)
- A security patch will be released as soon as possible
- A security advisory will be published after the patch is available

### If Declined

- We will provide a detailed explanation of why the issue does not constitute a security vulnerability
- We may suggest alternative reporting channels if the issue is valid but not security-related

## Security Best Practices

When deploying this MCP server:

### Protecting API Keys

- **Never commit your .env file to version control** - it is already in .gitignore
- Store Quickbase API tokens securely and rotate them regularly
- Use the principle of least privilege - only grant necessary permissions to API tokens
- Do not share your .env file or API keys via email, Teams, or other insecure channels

### Environment Security

- Keep Python, Node.js, and all dependencies up to date
- Run the MCP server only on trusted machines
- Restrict file system access to the quickbase-mcp directory
- Use Claude Desktop's security features and keep it updated

### Internal Use Only

- This MCP server is designed for internal TFG use only
- Do not expose the server to public networks
- Do not share repository access with unauthorized personnel
- Review and approve all code changes before deploying

## Known Security Considerations

- **API Key Storage**: API keys are stored in plaintext in the .env file. Ensure proper file permissions are set
- **Local Execution**: The MCP server runs locally and has access to your Quickbase data with the permissions of the provided API token
- **Data Transmission**: Communication with Quickbase occurs over HTTPS, but data is processed locally by Claude Desktop

## Dependencies

We regularly monitor and update dependencies for security vulnerabilities. If you discover a vulnerability in a dependency, please report it through the channels above.

## Questions?

If you have questions about this security policy, please contact Zachary Hancock at zhancock@tfgnet.com.
