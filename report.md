# Secure Coding Review: Python Login Program

## Objective
Find and fix security weaknesses in a small Python login program.

## Method
Manual code review and a scan with Bandit.

## Findings and fixes
| Issue | Severity | Risk | Fix |
|---|---|---|---|
| Hardcoded password | Low | Anyone reading the code sees it | User creates it when the program runs |
| Weak MD5 hashing (2 places) | High | Passwords are easy to crack | Salted PBKDF2-SHA256 |
| SQL injection | Medium | Login can be bypassed | Parameterized queries |
| Unsafe eval() | Medium | User can run any Python code | Accept only numbers |

## Results
- Before: 5 Bandit warnings (2 High, 2 Medium, 1 Low)
- After: no issues identified

## Testing
- Correct password: login successful
- SQL injection input `admin' --` on the fixed program: login failed
- SQL injection input `admin' --` on the original program: login successful without the password

## Limitations
This is a small practice program. A clean Bandit scan does not prove the code is completely secure. A real system would also need limits on login attempts.