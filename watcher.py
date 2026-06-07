import time
import argparse
import re
from alert import check_line_alert

CRITICAL_PATTERN = re.compile(r'(CRITICAL|FATAL|ERROR|500|502|503)', re.IGNORECASE)

def watch_log(filepath):
    print(f"👁️  Watching: {filepath} (Ctrl+C to stop)\n")
    try:
        with open(filepath, 'r') as f:
            f.seek(0, 2)  # Go to end of file
            while True:
                line = f.readline()
                if line:
                    if CRITICAL_PATTERN.search(line):
                        print(f"🚨 {line.strip()}")
                        check_line_alert(line)
                    else:
                        print(f"   {line.strip()}")
                else:
                    time.sleep(0.5)
    except KeyboardInterrupt:
        print("\n⏹️  Stopped watching.")
    except FileNotFoundError:
        print(f"❌ File not found: {filepath}")

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--file', required=True)
    args = parser.parse_args()
    watch_log(args.file)
