# CodeAlpha Cyber Security Internship — Task 3: Secure Coding Review

## Project Overview
This project demonstrates a *Secure Coding Review* on a Python SQLite authentication script. The goal is to identify critical security flaws in `Vulnerable_app.py`, prove how they can be exploited, and implement industry-standard fixes in `Secure_app.py`.

---

## Files in This Repository
* `Vulnerable_app.py` — Contains intentional security vulnerabilities for testing and demonstration.
* `Secure_app.py` — The remediated version with all vulnerabilities patched.

---

## Vulnerabilities Identified & Remediated

| # | Vulnerability | Risk Level | Flaw in `Vulnerable_app.py` | Fix in `Secure_app.py` |
| :--- | :--- | :--- | :--- | :--- |
| *1* | *SQL Injection (SQLi)* | Critical | User inputs (`username` and `password`) were concatenated       directly into the SQL query using Python f-strings, allowing attackers to bypass login with `' OR '1'='1`. | Replaced string formatting with parameterized queries (`?` placeholders) so user input is treated strictly as data, not executable SQL. |

| *2* | *Hardcoded Secrets* | High | `SECRET_API_KEY` was stored in plain text directly inside the source code, exposing credentials if pushed to version control. | Loaded the secret dynamically from system environment variables using `os.environ.get()`. |

| *3* | *Plaintext Password Storage* | High | Passwords were saved and queried in plain text inside SQLite, leaving user accounts exposed if the database is leaked. | Hashed passwords using SHA-256 (`hashlib.sha256`) before storing and verifying them in the database. |

---

## Proof of Concept (Before vs. After)

### Before (`Vulnerable_app.py`)
* *Payload:* `login("admin' OR '1'='1", "anything")`
* *Result:* Bypassed authentication and returned the `admin` record in plain text: 
`('admin', 'admin123')`.

### After (`Secure_app.py`)
* *Payload:* `login("admin' OR '1'='1", "anything")`
* *Result:* Attack blocked (`None`). Valid logins verify against the SHA-256 hash instead of plain text.

---

## How to Run Locally
```bash
# Run the vulnerable version to observe the SQL injection exploit
python Vulnerable_app.py

# Run the patched version to verify the fixes
python Secure_app.py
```