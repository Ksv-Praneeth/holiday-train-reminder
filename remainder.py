import os
import requests
from datetime import date, timedelta
import pandas as pd

BOT_TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

holidays_df = pd.read_csv("holidays.csv").dropna()

for _, row in holidays_df.iterrows():
    start_date = pd.to_datetime(row["start_date"]).date()
    booking_open = start_date - timedelta(days=60)
    days_left = (booking_open - date.today()).days

    if 0 <= days_left <= 7:
        if days_left == 0:
            msg = f"URGENT! lanje {row['Holiday']} ({start_date}) train book cheukova evaritho ninu denguthnaru"
        else:
            msg = f"{row['Holiday']} ({start_date}) booking ki inka {days_left} days matrame unnayi! pukesh chesukova (Opens: {booking_open})"

        url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
        payload = {"chat_id": CHAT_ID, "text": msg}
        r = requests.post(url, json=payload)
        print(f"Notification sent for {row['Holiday']}! Status: {r.status_code}")
