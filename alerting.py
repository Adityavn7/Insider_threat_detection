import pandas as pd
import requests

TELEGRAM_TOKEN = "ENTER_YOUR_TELEGRAM_TOKEN_HERE"
TELEGRAM_CHAT_ID = "ENTER_YOUR_CHAT_ID_HERE"

def send_alerts():
    df = pd.read_csv("alerts.csv")
    
    fail_counts = df[df['status'] == 'failure'].groupby(['user', 'ip']).size().reset_index(name='fail_count')
    
    for _, row in df.iterrows():
        fail_row = fail_counts[(fail_counts['user'] == row['user']) & (fail_counts['ip'] == row['ip'])]
        if not fail_row.empty and fail_row.iloc[0]['fail_count'] >= 5:
            message = (
                f"🚨 *Multiple Failed Logins Detected!*\n\n"
                f"*User:* {row['user']}\n"
                f"*Time:* {row['timestamp']}\n"
                f"*IP:* {row['ip']}\n"
                f"*Status:* {row['status']}\n"
                f"*Note:* More than 5 failures from this IP!"
            )
        else:
            message = (
                f"🚨 *Insider Threat Alert!*\n\n"
                f"*User:* {row['user']}\n"
                f"*Time:* {row['timestamp']}\n"
                f"*IP:* {row['ip']}\n"
                f"*Status:* {row['status']}"
            )
        
        url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
        payload = {
            "chat_id": TELEGRAM_CHAT_ID,
            "text": message,
            "parse_mode": "Markdown"
        }
        requests.post(url, data=payload)

    print("✅ Alerts sent to Telegram!")

if __name__ == "__main__":
    send_alerts()
