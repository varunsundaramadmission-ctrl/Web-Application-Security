# OWASP Top 10 (2021) – Learning Analysis

The OWASP Top 10 is an awareness document describing major web application security risk categories. This project uses it as a study checklist, not as a claim of complete compliance.

1. **Broken Access Control** – enforce authorization on every protected server-side route. The demo checks login state and role on protected routes.
2. **Cryptographic Failures** – protect sensitive data in transit and at rest. The demo stores password hashes rather than plaintext passwords; production deployment must use HTTPS.
3. **Injection** – keep untrusted input separate from database commands. The demo uses parameterized SQLite queries.
4. **Insecure Design** – identify security requirements and abuse cases early; use threat modelling and secure defaults.
5. **Security Misconfiguration** – disable debug mode in deployment, configure headers, and remove development secrets.
6. **Vulnerable and Outdated Components** – keep dependencies supported and review updates regularly.
7. **Identification and Authentication Failures** – use secure password storage, session management, and appropriate login protections.
8. **Software and Data Integrity Failures** – verify trusted updates and dependencies; protect build and deployment pipelines.
9. **Security Logging and Monitoring Failures** – record relevant security events and monitor them while protecting log data.
10. **Server-Side Request Forgery (SSRF)** – validate and restrict server-side outbound requests when an application fetches user-supplied URLs.

## Scope note
The lab demonstrates only selected controls. It does not implement every mitigation for these categories and must not be presented as production-ready.
