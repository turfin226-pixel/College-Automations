import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options

# --- Configuration ---
LINKEDIN_EMAIL = "your_email@example.com"
LINKEDIN_PASSWORD = "your_password"
COLLEGE_NAME = "Delhi Technological University"

def connect_with_alumni():
    print(f"🤖 AlumniNetworker started: Searching for alumni from {COLLEGE_NAME}...")
    
    options = Options()
    options.add_experimental_option("detach", True) # Keep browser open after script finishes
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    
    # 1. Open LinkedIn Login Page
    driver.get("https://www.linkedin.com/login")
    time.sleep(2)
    
    # NOTE: Hardcoding credentials is not recommended.
    # In a real scenario, use environment variables or prompt the user.
    # For safety, the script pauses here so you can manually log in if preferred.
    print("🔑 Please log into LinkedIn in the opened browser window.")
    print("⏳ Waiting 30 seconds for manual login (or you can add credentials in the script)...")
    
    # Uncomment the following block if you want the script to auto-login
    """
    driver.find_element(By.ID, "username").send_keys(LINKEDIN_EMAIL)
    driver.find_element(By.ID, "password").send_keys(LINKEDIN_PASSWORD)
    driver.find_element(By.XPATH, "//button[@type='submit']").click()
    """
    
    time.sleep(30) # Wait for login
    
    # 2. Search for Alumni
    search_query = f"{COLLEGE_NAME} Alumni"
    search_url = f"https://www.linkedin.com/search/results/people/?keywords={search_query.replace(' ', '%20')}"
    
    print(f"🔍 Navigating to search: {search_url}")
    driver.get(search_url)
    time.sleep(5)
    
    # 3. Find and click "Connect" buttons
    print("🤝 Looking for 'Connect' buttons...")
    
    buttons = driver.find_elements(By.TAG_NAME, "button")
    connect_count = 0
    
    for btn in buttons:
        if btn.text == "Connect":
            try:
                btn.click()
                time.sleep(2)
                
                # Sometime LinkedIn asks to add a note
                # Find the "Send without a note" or "Send" button
                send_buttons = driver.find_elements(By.XPATH, "//button[contains(., 'Send')]")
                for send_btn in send_buttons:
                    if send_btn.is_displayed():
                        send_btn.click()
                        time.sleep(1)
                        break
                        
                connect_count += 1
                print(f"✅ Connection request sent! ({connect_count})")
                time.sleep(3) # Wait before sending next request to avoid spam detection
                
                if connect_count >= 5: # Limit to 5 for safety during testing
                    break
            except Exception as e:
                print(f"⚠️ Could not click connect button: {e}")
                
    print(f"🎉 Process completed! Sent {connect_count} connection requests.")

if __name__ == "__main__":
    connect_with_alumni()
