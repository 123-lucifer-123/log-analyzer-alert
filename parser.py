import re
from collections import Counter

# Regex patterns
PATTERNS = {
    'CRITICAL': re.compile(r'(CRITICAL|FATAL|EMERGENCY)', re.IGNORECASE),
    'ERROR':    re.compile(r'(ERROR|\b500\b|\b502\b|\b503\b)', re.IGNORECASE),
    'WARNING':  re.compile(r'(WARN|WARNING|\b404\b|\b401\b|\b403\b)', re.IGNORECASE),
    'INFO':     re.compile(r'(INFO|\b200\b|\b201\b)', re.IGNORECASE),
}

IP_PATTERN = re.compile(r'\b(?:\d{1,3}\.){3}\d{1,3}\b')
FAILED_LOGIN = re.compile(r'(failed|invalid|unauthorized|401)', re.IGNORECASE)

def parse_log_file(filepath):
    counts = {'CRITICAL': 0, 'ERROR': 0, 'WARNING': 0, 'INFO': 0}
    error_messages = []
    ip_failures = Counter()
    total_lines = 0

    try:
        with open(filepath, 'r', errors='ignore') as f:
            for line in f:
                total_lines += 1

                # Classify line
                for level, pattern in PATTERNS.items():
                    if pattern.search(line):
                        counts[level] += 1
                        if level in ['CRITICAL', 'ERROR']:
                            error_messages.append(line.strip())
                        break

                # Track suspicious IPs (failed logins)
                if FAILED_LOGIN.search(line):
                    ips = IP_PATTERN.findall(line)
                    for ip in ips:
                        ip_failures[ip] += 1

    except FileNotFoundError:
        print(f"❌ File not found: {filepath}")
        return {}

    top_errors = Counter(error_messages).most_common(10)
    suspicious_ips = [(ip, count) for ip, count in ip_failures.most_common(10) if count >= 5]

    return {
        'total_lines': total_lines,
        'counts': counts,
        'top_errors': top_errors,
        'suspicious_ips': suspicious_ips,
        'filepath': filepath
    }
