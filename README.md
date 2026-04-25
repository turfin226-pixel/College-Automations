# 🚀 College Automations Suite

A collection of 4 powerful, Python-based automation scripts designed to streamline a college student's daily life. These bots run completely locally, requiring zero paid AI API keys. 

## 🛠️ The Projects

### 1. InternBot (LinkedIn Auto-Searcher)
Automatically searches LinkedIn for new internship/job postings based on your keywords and filters, saving you hours of manual scrolling.
- **Tech Stack:** Python, Selenium, WebDriverManager
- **How to use:** Run `python InternBot/intern_bot.py`. The bot will open Chrome, search for your target role, and extract all relevant application links.

### 2. MeetAutomator (Auto Class Joiner)
Never miss a morning class again. This script reads your weekly timetable and automatically joins your Google Meet or Zoom classes at the exact scheduled time.
- **Tech Stack:** Python, Schedule, Webbrowser
- **How to use:** Update the `TIMETABLE` dictionary in `MeetAutomator/auto_joiner.py` with your schedule, then run `python MeetAutomator/auto_joiner.py`.

### 3. NoticeBot (College Notice Scraper)
Constantly checking the college website for new announcements? NoticeBot scrapes the site and brings the latest notices directly to you.
- **Tech Stack:** Python, Requests, BeautifulSoup4
- **How to use:** Update `COLLEGE_URL` and `CSS_SELECTOR` in `NoticeBot/notice_scraper.py` according to your college's website. Run `python NoticeBot/notice_scraper.py`.

### 4. AlumniNetworker (Automated LinkedIn Networking)
Automatically connects with alumni from your college on LinkedIn. It searches for people who went to your university and sends them connection requests.
- **Tech Stack:** Python, Selenium
- **How to use:** Update the LinkedIn credentials and target URLs in `AlumniNetworker/linkedin_bot.py`. Run `python AlumniNetworker/linkedin_bot.py`.

---

## ⚙️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/turfin226-pixel/College-Automations.git
   cd College-Automations
   ```

2. **Install the required dependencies:**
   Make sure you have Python installed, then run:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure & Run:**
   Open any of the project folders, adjust the configuration variables (URLs, Timetables, etc.) to match your personal requirements, and run the script!

---

> **Disclaimer:** These tools are created for educational purposes. Please ensure you comply with the Terms of Service of platforms like LinkedIn when using automated web scraping/interaction tools.
