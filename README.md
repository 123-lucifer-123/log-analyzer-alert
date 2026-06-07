# 📋 Automated Log Analyzer & Alert System

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Shell](https://img.shields.io/badge/Shell_Script-121011?style=for-the-badge&logo=gnu-bash&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black)
![Regex](https://img.shields.io/badge/Regex-Pattern_Matching-orange?style=for-the-badge)

## 📌 Project Overview

An **automated log analysis tool** that parses application/server logs, detects error patterns, identifies anomalies, and sends alerts — simulating enterprise tools like Splunk, ELK Stack, and Azure Log Analytics.

---

## ✨ Features

- ✅ Parses Nginx, Apache, and application logs
- ✅ Detects ERROR, WARNING, CRITICAL patterns
- ✅ Identifies failed login attempts / brute force
- ✅ Finds top error sources and IPs
- ✅ Generates daily summary report
- ✅ Real-time log watching (tail -f style)
- ✅ Email alerts on critical patterns
- ✅ Outputs clean HTML report

---

## 🛠️ Tech Stack

| Category | Tools |
|---|---|
| Language | Python 3, Bash |
| Parsing | Regex, re module |
| Reporting | HTML, CSV |
| Alerting | SMTP Email |
| Log Types | Nginx, Apache, Syslog, App logs |

---

## 📁 Project Structure

```
log-analyzer-alert/
│
├── analyzer.py              # Main log analyzer
├── parser.py                # Log parsing & regex patterns
├── reporter.py              # HTML/CSV report generator
├── watcher.py               # Real-time log watcher
├── alert.py                 # Alert system
├── config.py                # Configuration
├── requirements.txt
├── sample_logs/
│   ├── nginx_access.log     # Sample Nginx log
│   └── app_error.log        # Sample app error log
└── README.md
```

---

## 🚀 Getting Started

```bash
# 1. Clone the repo
git clone https://github.com/123-lucifer-123/log-analyzer-alert.git
cd log-analyzer-alert

# 2. Install dependencies
pip install -r requirements.txt

# 3. Analyze a log file
python analyzer.py --file sample_logs/nginx_access.log

# 4. Watch logs in real-time
python watcher.py --file /var/log/nginx/access.log

# 5. Generate HTML report
python reporter.py --output report.html
```

---

## 📊 Sample Report Output

```
============================================
   LOG ANALYSIS REPORT
   Generated: 2026-06-07 10:00:00
============================================
📄 File Analyzed : nginx_access.log
📏 Total Lines   : 10,432
⏱️  Time Range   : 2026-06-06 00:00 → 2026-06-07 00:00

─── Error Summary ───────────────────────────
🚨 CRITICAL  : 12
⚠️  ERROR     : 87
⚡ WARNING   : 234
ℹ️  INFO      : 10,099

─── Top Error Types ─────────────────────────
1. [500] Internal Server Error     - 45 occurrences
2. [404] Not Found                 - 38 occurrences
3. [401] Unauthorized              - 12 occurrences

─── Suspicious Activity ─────────────────────
⚠️  Possible brute force from: 192.168.1.105 (45 failed logins)
============================================
```

---

## 👤 Author

**Nayan Nayak**
- LinkedIn: [linkedin.com/in/nayan-nayak-236803358](https://www.linkedin.com/in/nayan-nayak-236803358)
- GitHub: [github.com/123-lucifer-123](https://github.com/123-lucifer-123)
- Email: nayannayak2002@gmail.com
