import datetime

def generate_report(results, filepath):
    now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    counts = results.get('counts', {})

    errors_html = ''.join(
        f"<tr><td>{msg[:80]}</td><td>{count}</td></tr>"
        for msg, count in results.get('top_errors', [])[:10]
    )
    ips_html = ''.join(
        f"<tr><td>⚠️ {ip}</td><td>{count} failed attempts</td></tr>"
        for ip, count in results.get('suspicious_ips', [])
    ) or "<tr><td colspan='2'>No suspicious activity detected ✅</td></tr>"

    html = f"""<!DOCTYPE html>
<html>
<head>
<title>Log Analysis Report</title>
<style>
  body {{ font-family: Arial; background: #1a1a2e; color: #eee; padding: 30px; }}
  h1 {{ color: #00d4ff; }}
  .card {{ background: #16213e; border-radius: 8px; padding: 20px; margin: 10px 0; }}
  .critical {{ color: #ff4444; }} .error {{ color: #ff8800; }}
  .warning {{ color: #ffcc00; }} .info {{ color: #00cc88; }}
  table {{ width: 100%; border-collapse: collapse; }}
  th, td {{ padding: 8px 12px; border-bottom: 1px solid #333; text-align: left; }}
  th {{ background: #0f3460; }}
</style>
</head>
<body>
<h1>📋 Log Analysis Report</h1>
<div class="card">
  <p>📄 <b>File:</b> {filepath}</p>
  <p>🕐 <b>Generated:</b> {now}</p>
  <p>📏 <b>Total Lines:</b> {results.get('total_lines', 0):,}</p>
</div>
<div class="card">
  <h2>Error Summary</h2>
  <p class="critical">🚨 CRITICAL: {counts.get('CRITICAL', 0)}</p>
  <p class="error">⚠️  ERROR: {counts.get('ERROR', 0)}</p>
  <p class="warning">⚡ WARNING: {counts.get('WARNING', 0)}</p>
  <p class="info">ℹ️  INFO: {counts.get('INFO', 0)}</p>
</div>
<div class="card">
  <h2>Top Errors</h2>
  <table><tr><th>Message</th><th>Count</th></tr>{errors_html}</table>
</div>
<div class="card">
  <h2>Suspicious Activity</h2>
  <table><tr><th>IP Address</th><th>Details</th></tr>{ips_html}</table>
</div>
</body></html>"""

    with open('report.html', 'w') as f:
        f.write(html)
