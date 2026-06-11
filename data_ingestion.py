import sqlite3
import pandas as pd
import argparse

def parse_log_line(line):
    parts = line.strip().split(',')
    timestamp = parts[0]
    user = parts[1]
    ip = parts[2]
    status = parts[3]
    return timestamp, user, ip, status

def ingest(file_path):
    conn = sqlite3.connect('logs.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS events (
            timestamp TEXT,
            user TEXT,
            ip TEXT,
            status TEXT
        )
    ''')

    with open(file_path, 'r') as f:
        for line in f:
            timestamp, user, ip, status = parse_log_line(line)
            c.execute('INSERT INTO events (timestamp, user, ip, status) VALUES (?, ?, ?, ?)', 
                      (timestamp, user, ip, status))

    conn.commit()
    conn.close()
    print("✅ Log ingestion complete!")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", required=True, help="Path to log file")
    args = parser.parse_args()
    ingest(args.file)
