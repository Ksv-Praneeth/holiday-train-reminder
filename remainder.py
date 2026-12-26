import requests
from datetime import date,timedelta
import pandas as pd
TOPIC="KSVPR_train_remiander-2027"
holidays_df=pd.read_csv("holidays.csv").dropna()
for _, row in holidays_df.iterows():
    start_date=pd.to_datetime(row["start_date"]).date()
    booking_open=start_date-timedelta(days==60)
    days_left=(booking_open-date.today()).days


    if 0<= days_left==7:
        if days_left == 0:
            msg = f"URGENT! lanje {row['Holiday']} ({start_date}) train book cheukova evaritho ninu denguthnaru"
        else:
            msg = f"{row['Holiday']} ({start_date}) booking ki inka {days_left} days matrame unnayi! pukesh chesukova (Opens: {booking_open})"
       
        requests.post(
            f"https://ntfy.sh/{TOPIC}",
            data=msg.encode("utf-8"),
            headers={"Title": "Train Booking Alert!", "Priority": "high"}
        )
        print(f"Notification sent for {row['Holiday']}!")
       