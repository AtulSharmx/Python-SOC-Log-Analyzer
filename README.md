# Python SOC Log Analyzer 

Just a simple Python script I built to parse raw Linux server logs and catch SSH brute-force attacks. 

### What it does
Instead of reading thousands of log lines manually, this script uses Regex to find failed login attempts and extracts the attacker's IP address. If a single IP fails to log in more than 5 times, the script triggers a brute-force alert. 

### Files in this repo
* `parser.py` - The actual Python script.
* `server.log` - Dummy SSH server logs I used to test the code.

### How to run it
Open your terminal in the folder and run:
```bash
python parser.py
```
