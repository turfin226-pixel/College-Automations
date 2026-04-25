import time
import schedule
import webbrowser
import os

# Your Class Timetable (Day, Time, Meet Link)
# Time should be in 24-hour format HH:MM
TIMETABLE = {
    "Monday": [
        {"time": "09:00", "subject": "Data Structures", "link": "https://meet.google.com/abc-defg-hij"},
        {"time": "11:30", "subject": "Web Development", "link": "https://meet.google.com/xyz-uvwx-abc"}
    ],
    "Tuesday": [
        {"time": "10:00", "subject": "Operating Systems", "link": "https://meet.google.com/test-link-123"}
    ]
}

def join_class(subject, link):
    print(f"\n🚀 Time to join class: {subject}!")
    print(f"🔗 Opening link: {link}")
    # This will open the default web browser to the Meet link.
    # If the user is already logged into Google in their browser, they just need to click "Join".
    # (Full automation of clicking "Join" requires Selenium with an existing Chrome Profile)
    webbrowser.open(link)

def setup_schedule():
    import datetime
    today = datetime.datetime.now().strftime("%A")
    
    if today in TIMETABLE:
        print(f"📅 Setting up schedule for today ({today}):")
        for cls in TIMETABLE[today]:
            print(f"   - {cls['time']} : {cls['subject']}")
            # Schedule the job
            schedule.every().day.at(cls['time']).do(join_class, subject=cls['subject'], link=cls['link'])
    else:
        print(f"🎉 No classes scheduled for today ({today})! Enjoy your day.")

if __name__ == "__main__":
    print("🤖 MeetAutomator started. Listening for classes...")
    setup_schedule()
    
    # Keep the script running
    while True:
        schedule.run_pending()
        time.sleep(30) # Check every 30 seconds
