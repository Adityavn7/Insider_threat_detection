import sqlite3
import pandas as pd

def build_baseline():
    conn = sqlite3.connect('logs.db')
    df = pd.read_sql_query("SELECT * FROM events", conn)
    baseline = df.groupby('user').agg({
        'ip': pd.Series.nunique,
        'timestamp': 'count'
    }).reset_index().rename(columns={'ip': 'unique_ips', 'timestamp': 'total_logins'})
    baseline.to_csv("baseline.csv", index=False)
    conn.close()
    print("✅ Baseline built and saved!")

if __name__ == "__main__":
    build_baseline()
