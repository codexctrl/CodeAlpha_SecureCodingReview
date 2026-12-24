# Secure Coding Review

A Python-based cybersecurity project focused on identifying, analyzing, and fixing common security vulnerabilities in a login application.

## Project Overview

This project demonstrates a secure coding review process by comparing an intentionally vulnerable Python login application with its corrected implementation.

The objective is to understand common security weaknesses, analyze their potential impact, and apply secure coding practices to prevent them.

## Objectives

- Identify common application security vulnerabilities.
- Understand how insecure coding practices affect application security.
- Implement secure alternatives.
- Perform static security analysis using Bandit.
- Document findings and remediation techniques.

## Vulnerabilities Identified

| Vulnerability | Security Improvement |
|---|---|
| Hardcoded password | Runtime password creation |
| Weak MD5 hashing | Salted PBKDF2-SHA256 |
| SQL Injection | Parameterized SQL queries |
| Unsafe eval() | Numeric input validation |

## Technologies Used

- Python
- SQLite
- Hashlib
- HMAC
- Bandit
- Git and GitHub

## Project Structure

```text
CodeAlpha_SecureCodingReview/
│
├── vulnerable_app.py
├── fixed_app.py
├── report.md
├── README.md
│
└── screenshots/
```

## How It Works

### 1. Vulnerable Application

The original application demonstrates common insecure coding practices, including weak password hashing, SQL query construction using user input, hardcoded credentials, and unsafe expression evaluation.

### 2. Secure Implementation

The corrected application demonstrates:

- PBKDF2-HMAC-SHA256 password hashing.
- Random salt generation.
- Parameterized SQL queries.
- Constant-time password comparison.
- Numeric input validation.

### 3. Security Analysis

Bandit is used to perform static security analysis on the Python source code.

## Running the Project

Make sure Python is installed.

Run the vulnerable demonstration locally in a controlled environment:

```bash
python vulnerable_app.py
```

Run the corrected application:

```bash
python fixed_app.py
```

Install Bandit:

```bash
python -m pip install bandit
```

Scan the vulnerable application:

```bash
python -m bandit vulnerable_app.py
```

Scan the corrected application:

```bash
python -m bandit fixed_app.py
```

## Security Report

Refer to [report.md](report.md) for the vulnerability findings, severity assessment, remediation methods, and testing observations.

## Limitations

This is an educational security review project, not a production-ready authentication system.

A clean static analysis result does not guarantee that an application is completely secure. Additional testing and security controls would be necessary for real-world deployment.

## Project Status

- [x] Vulnerability identification
- [x] Secure password hashing
- [x] SQL injection remediation
- [x] Input validation
- [x] Initial security report
- [ ] Automated security testing
- [ ] Continuous integration
- [ ] Expanded security documentation

## Author

**codexctrl**

CodeAlpha Cybersecurity Internship Project
