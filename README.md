# Module 03 – Web Application Security

A beginner-friendly Flask project demonstrating selected web application security concepts: authentication, authorization, password hashing, sessions, parameterized SQL, input validation, and browser security headers.

## Features
- Login page with Werkzeug password hashing
- Parameterized SQLite query
- Login-protected dashboard
- Role-protected admin route
- Session clearing on login and logout
- Content Security Policy and other response security headers
- Pytest checks for key behaviours
- Learning documents in `docs/`

## Requirements
- Python 3.10 or newer
- pip

## Run on Windows (PowerShell)
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
py run.py
```

Open `http://127.0.0.1:5000/`.

## Demo login
- Username: `student`
- Password: `LearnSecure123!`

This account is created automatically for local learning. Do not use these credentials in a deployed application.

## Run tests
```powershell
pytest
```

## Repository structure
```text
Module-03-Web-Application-Security/
├── app/
│   ├── __init__.py
│   ├── db.py
│   ├── security.py
│   └── templates/
├── docs/
│   ├── DEMO_WALKTHROUGH.md
│   ├── OWASP_TOP_10_ANALYSIS.md
│   └── VULNERABILITY_ASSESSMENT_REPORT.md
├── tests/
│   └── test_security.py
├── .gitignore
├── requirements.txt
└── run.py
```

## Security limitations
This is a classroom demonstration, not production-ready software. It does not yet include CSRF protection, login rate limiting, security audit logging, production secret management, or HTTPS configuration. The development fallback secret must be replaced with a strong environment-provided secret before any deployment. Add and verify these controls before real use.

## Learning outcomes
After reviewing and running this project, you should be able to explain the HTTP request/response flow, cookies and sessions, authentication versus authorization, selected OWASP Top 10 risks, and basic secure coding practices.
