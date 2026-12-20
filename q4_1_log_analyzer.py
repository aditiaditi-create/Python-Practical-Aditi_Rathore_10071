# Name: Aditi Rathore
# Roll Number: 10071
# Unit: 4
# Question Number: 4.1 - Multi-File Log Analyzer & Report Generator
import re
from collections import Counter
from datetime import datetime

LOG_LINES = [
    "2026-01-10 08:00:01 INFO Server started successfully",
    "2026-01-10 08:01:15 INFO User login successful for user admin",
    "2026-01-10 08:05:42 WARNING Disk usage is above 80 percent",
    "2026-01-10 08:10:09 INFO Request processed in 120 ms",
    "2026-01-10 08:15:33 ERROR Database connection failed",
    "2026-01-10 08:15:45 INFO Retrying database connection",
    "2026-01-10 08:16:02 INFO Database connection restored",
    "2026-01-10 08:30:11 WARNING Memory usage is high",
    "2026-01-10 08:45:27 INFO User logout successful for user admin",
    "2026-01-10 09:00:00 INFO Scheduled backup started",
    "2026-01-10 09:12:48 ERROR Backup failed disk is full",
    "2026-01-10 09:13:05 WARNING Cleaning old backup files",
    "2026-01-10 09:20:19 INFO Backup completed successfully",
    "2026-01-10 09:35:50 INFO Request processed in 95 ms",
    "2026-01-10 09:40:22 ERROR Timeout while calling payment service",
    "2026-01-10 09:41:00 WARNING Payment service response is slow",
    "2026-01-10 09:50:31 INFO User login successful for user guest",
    "2026-01-10 10:05:14 INFO Request processed in 110 ms",
    "2026-01-10 10:15:39 ERROR Unauthorized access attempt detected",
    "2026-01-10 10:30:00 INFO Server health check passed",
    "2026-01-10 10:45:12 WARNING Certificate expires in 10 days",
    "2026-01-10 11:00:00 INFO Server shutdown initiated",
]

LOG_FILE, REPORT_FILE, AUDIT_FILE = "server.log", "report.txt", "audit.txt"


def create_log():
    with open(LOG_FILE, "w") as f:                       # write mode
        f.write("\n".join(LOG_LINES) + "\n")


def analyze():
    total_lines = total_words = total_chars = 0
    levels = Counter()
    word_counter = Counter()
    ignore = {"the", "is", "in", "for", "to", "a", "of", "on", "or"}

    with open(LOG_FILE, "r") as f:                       # read mode
        for line in f:
            total_lines += 1
            total_chars += len(line)
            words = line.split()
            total_words += len(words)
            for lvl in ("INFO", "WARNING", "ERROR"):
                if lvl in words:
                    levels[lvl] += 1
            # frequent words: only from the message part (ignore date/time/level)
            message = " ".join(words[3:])
            for w in re.findall(r"[a-zA-Z]+", message.lower()):
                if w not in ignore:
                    word_counter[w] += 1
    return total_lines, total_words, total_chars, levels, word_counter.most_common(5)


def write_report(lines, words, chars, levels, top5):
    with open(REPORT_FILE, "w") as f:
        f.write("=" * 40 + "\n        SERVER LOG REPORT\n" + "=" * 40 + "\n")
        f.write(f"Total lines      : {lines}\n")
        f.write(f"Total words      : {words}\n")
        f.write(f"Total characters : {chars}\n\n")
        f.write("Severity counts:\n")
        for lvl in ("INFO", "WARNING", "ERROR"):
            f.write(f"  {lvl:<8}: {levels[lvl]}\n")
        f.write("\nTop 5 most frequent words (message text):\n")
        for i, (w, c) in enumerate(top5, 1):
            f.write(f"  {i}. {w:<12} {c}\n")


def append_audit():
    with open(AUDIT_FILE, "a") as f:                     # append mode
        f.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")


def main():
    create_log()
    stats = analyze()
    write_report(*stats)
    append_audit()
    with open(REPORT_FILE) as f:
        print(f.read())
    print(f"Files created/updated: {LOG_FILE}, {REPORT_FILE}, {AUDIT_FILE}")


if __name__ == "__main__":
    main()
