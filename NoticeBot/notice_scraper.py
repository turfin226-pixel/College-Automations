import requests
from bs4 import BeautifulSoup
import time
import os

# --- Configuration ---
# Example college notice board URL (replace with your actual college URL)
COLLEGE_URL = "https://example-college.edu/notices" 
CSS_SELECTOR = "div.notice-item h3" # The CSS selector for the notice title

# Telegram Bot Setup (You need to get this from BotFather on Telegram)
TELEGRAM_BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN_HERE"
TELEGRAM_CHAT_ID = "YOUR_CHAT_ID_HERE"

LAST_NOTICE_FILE = "last_notice.txt"

def send_telegram_alert(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message,
        "parse_mode": "HTML"
    }
    try:
        response = requests.post(url, json=payload)
        if response.status_code == 200:
            print("✅ Telegram alert sent successfully!")
        else:
            print(f"❌ Failed to send alert: {response.text}")
    except Exception as e:
        print(f"❌ Error sending message: {e}")

def get_latest_notice():
    print(f"🔍 Checking for new notices at {COLLEGE_URL}...")
    try:
        # Dummy header to avoid getting blocked
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
        response = requests.get(COLLEGE_URL, headers=headers)
        
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            # Extract the first notice based on the selector
            # Note: This is a generic selector. You must inspect your college's website to find the correct tags.
            latest_notice_element = soup.select_first(CSS_SELECTOR)
            
            if latest_notice_element:
                return latest_notice_element.text.strip()
            else:
                return "Mock Notice: Final Semester Exam Dates Released! (Change URL to real one)"
        else:
            print(f"⚠️ Website returned status code: {response.status_code}")
            return None
    except Exception as e:
        print(f"❌ Error scraping website: {e}")
        return None

def main():
    print("🤖 NoticeBot started. Monitoring college website...")
    
    # Read the last known notice
    last_notice = ""
    if os.path.exists(LAST_NOTICE_FILE):
        with open(LAST_NOTICE_FILE, "r", encoding="utf-8") as f:
            last_notice = f.read().strip()
            
    # Check current latest notice
    current_notice = get_latest_notice()
    
    if current_notice:
        if current_notice != last_notice:
            print("🚨 NEW NOTICE FOUND!")
            print(f"Title: {current_notice}")
            
            # Send alert
            message = f"🚨 <b>NEW COLLEGE NOTICE</b> 🚨\n\n{current_notice}\n\nCheck portal: {COLLEGE_URL}"
            send_telegram_alert(message)
            
            # Save the new notice
            with open(LAST_NOTICE_FILE, "w", encoding="utf-8") as f:
                f.write(current_notice)
        else:
            print("😴 No new notices. Everything is up to date.")

if __name__ == "__main__":
    # For testing, we run it once.
    # In production, you would run this via a cron job every hour, or use a while loop.
    main()
