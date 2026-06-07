import datetime

CRITICAL_THRESHOLD = 10  # Alert if more than 10 critical errors

def check_and_alert(results):
    counts = results.get('counts', {})
    if counts.get('CRITICAL', 0) >= CRITICAL_THRESHOLD:
        _log_alert(f"HIGH CRITICAL count: {counts['CRITICAL']} errors detected!")

    if results.get('suspicious_ips'):
        for ip, count in results['suspicious_ips']:
            _log_alert(f"Brute force suspected from IP: {ip} ({count} failures)")

def check_line_alert(line):
    if any(kw in line.upper() for kw in ['CRITICAL', 'FATAL', '500']):
        _log_alert(f"Real-time alert: {line.strip()[:100]}")

def _log_alert(message):
    timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    alert_msg = f"[{timestamp}] ALERT: {message}"
    print(f"\n🚨 {alert_msg}")
    with open('logs/alerts.log', 'a') as f:
        f.write(alert_msg + "\n")
