# Endpoint Exposure Auditor (Defensive Security Project)

This project is a **defensive security auditing tool** that inspects whether
commonly known sensitive endpoints (e.g. admin or login pages) are exposed on a web service.

It was developed for **educational and portfolio purposes**, focusing on
security awareness, ethical design, and HTTP-based exposure analysis.

---

## 🔍 Project Overview

Given a base URL and a predefined wordlist of endpoint paths, this tool:

- Appends each path to the base URL
- Sends HTTP requests (HEAD with GET fallback)
- Analyzes HTTP status codes
- Classifies endpoint exposure levels

The goal is to **identify unintentionally exposed administrative or sensitive endpoints**
from a defensive security perspective.

---

## 🛡️ Ethical & Safety Design

This project is **not an attack tool**.

To prevent misuse, the following safeguards are implemented:

- Allowlist-based host validation (local / authorized targets only)
- Request rate limiting
- Clear separation between lab environment and real-world systems

⚠️ **This tool must only be used on systems you own or have explicit permission to test.**

---

## 🧪 Local Test Environment (Flask Lab)

A local Flask server is included to safely demonstrate endpoint exposure scenarios.

The lab server simulates:
- Publicly accessible admin endpoint (200 OK)
- Forbidden admin endpoint (403 Forbidden)
- Login page
- Non-existent endpoints (404 Not Found)

This allows controlled and ethical testing without targeting real systems.

---

## 🚀 How to Run (Local Demo)

### 1. Install dependencies
```bash
python -m pip install -r requirements.txt
```

### 2. Start the local test server
```bash
python server.py
```

The server runs at:
```
http://127.0.0.1:8000
```

### 3. Run the auditor
```bash
python auditor.py
```

---

## 📊 Example Output

```
200   ok          http://127.0.0.1:8000/admin
403   forbidden   http://127.0.0.1:8000/admin.php
404   not_found   http://127.0.0.1:8000/wp-admin/
```

---

## 🧠 Security Insight

From a defensive standpoint:

- **403 Forbidden** still reveals endpoint existence
- **404 Not Found** is often preferable for sensitive paths
- Endpoint exposure should be mitigated with:
  - Proper access control
  - Consistent response handling
  - Rate limiting and IP-based restrictions

---

## 🛠️ Tech Stack

- Python 3
- Flask (local lab server)
- requests
- HTTP / REST fundamentals

---

## 📁 Project Structure

```
├─ auditor.py        # Endpoint exposure auditing script
├─ server.py         # Local Flask lab server
├─ requirements.txt
└─ README.md
```

---

## 📌 Disclaimer

This project is intended for **educational and defensive security purposes only**.
Unauthorized use against third-party systems is strictly prohibited.
