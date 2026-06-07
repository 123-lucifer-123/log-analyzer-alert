import argparse
import datetime
from parser import parse_log_file
from reporter import generate_report
from alert import check_and_alert

def analyze(filepath):
    print(f"\n🔍 Analyzing: {filepath}")
    print("="*50)

    results = parse_log_file(filepath)

    print(f"📄 Total Lines   : {results['total_lines']}")
    print(f"🚨 CRITICAL      : {results['counts']['CRITICAL']}")
    print(f"⚠️  ERROR         : {results['counts']['ERROR']}")
    print(f"⚡ WARNING       : {results['counts']['WARNING']}")
    print(f"ℹ️  INFO           : {results['counts']['INFO']}")

    print("\n─── Top Errors ──────────────────────────────")
    for msg, count in results['top_errors'][:5]:
        print(f"  [{count}x] {msg[:70]}")

    print("\n─── Suspicious IPs ──────────────────────────")
    for ip, count in results['suspicious_ips'][:5]:
        print(f"  ⚠️  {ip} - {count} failed attempts")

    check_and_alert(results)
    generate_report(results, filepath)
    print("\n✅ Analysis complete! Report saved to: report.html")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Log Analyzer')
    parser.add_argument('--file', required=True, help='Path to log file')
    args = parser.parse_args()
    analyze(args.file)
