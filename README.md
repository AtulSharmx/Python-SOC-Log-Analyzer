# 🛡️ Python SOC Log Analyzer

A lightweight Python script that parses raw Linux SSH server logs and automatically detects brute-force attacks using Regex.

---

## 📌 What it does

Reading thousands of server log lines manually is painful. This script automates it:

- Scans through raw `auth.log` / `sshd` log entries
- Uses **Regex** to extract IPs from failed SSH login attempts
- Counts how many times each IP failed
- **Triggers a brute-force alert** if a single IP fails more than **5 times**

---

## 🗂️ Files

| File | Description |
|------|-------------|
| `parser.py` | Main Python script |
| `server.log` | Dummy SSH logs used for testing |
| `screenshots/terminal_alert.png` | Sample output from terminal |

---

## ▶️ How to run

```bash
python parser.py
```

Make sure `server.log` is in the same folder as `parser.py`.

---

## 🖥️ Sample Output

```
--- ALERT REPORT ---
Bro someone is hacking: 192.168.1.105 failed 9 times
Bro someone is hacking: 203.0.113.42 failed 7 times
```

![Terminal Output](screenshots/terminal_alert.png)

---

## 🔧 Built With

- Python 3
- `re` module (standard library, no installs needed)

---

## 👤 Author

**AtulSharmx** — BCA Student | Learning Cybersecurity & Pytho
