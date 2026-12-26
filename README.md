# holiday-train-reminder
# Holiday Train Booking Radar

Built this because I kept missing  IRCTC booking window for college holidays and getting stuck on waitlists. 

This project tracks upcoming holiday dates, calculates the exact day ticket bookings open (60 days prior), shows matching trains on my route (`KPD ↔ SC`), and pings me on Telegram automatically when a booking window is within 7 days.

## What it does
- **Streamlit Dashboard (`app.py`):** Shows all upcoming holidays, booking open dates, and filters onward/return trains from `trains.csv` based on the day of the week.
- **Automated Telegram Alerts (`reminder.py`):** Runs on a schedule using GitHub Actions and sends a Telegram message whenever a holiday's booking date is 7 days away or opening today.

## Built with
- Python & Pandas
- Streamlit
- GitHub Actions
- Telegram Bot API

## Running it locally
```bash
pip install streamlit pandas requests
streamlit run app.py
