import sqlite3
import pandas as pd

def detect_anomalies():
    conn = sqlite3.connect('logs.db')
    df = pd.read_sql_query("SELECT * FROM events", conn)
    baseline = pd.read_csv("baseline.csv")

    merged = df.merge(baseline, on='user', how='left')

    # Identify new IPs
    merged['new_ip'] = merged.apply(
        lambda row: 1 if row['ip'] not in df[df['user'] == row['user']]['ip'].unique() else 0,
        axis=1
    )

    # Count failed attempts per user
    fail_counts = df[df['status'] == 'failure'].groupby('user').size().reset_index(name='fail_count')
    merged = merged.merge(fail_counts, on='user', how='left')
    merged['fail_count'] = merged['fail_count'].fillna(0)

    # Flag as anomaly if new IP or >5 failures
    merged['is_anomaly'] = merged.apply(
        lambda row: 1 if row['new_ip'] == 1 or row['fail_count'] >= 5 else 0,
        axis=1
    )

    anomalies = merged[merged['is_anomaly'] == 1]

    if not anomalies.empty:
        anomalies[['timestamp', 'user', 'ip', 'status']].drop_duplicates().to_csv("alerts.csv", index=False)
        print("🚨 Anomalies detected and saved to alerts.csv!")
    else:
        print("✅ No anomalies detected.")

    conn.close()

if __name__ == "__main__":
    detect_anomalies()
