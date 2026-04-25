import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options

def search_internships(role="Frontend Developer Intern", location="Remote"):
    print(f"🤖 InternBot started: Searching for '{role}' in '{location}'...")
    
    # Setup Chrome options
    options = Options()
    options.add_experimental_option("detach", True) # Keep browser open after script finishes
    
    # Initialize WebDriver
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    
    # Navigate to LinkedIn Jobs (without login to see public listings)
    # Note: To auto-apply, you would need to add login logic and handle CAPTCHAs.
    # For safety and automation, we will scrape public job listings first.
    search_url = f"https://www.linkedin.com/jobs/search?keywords={role.replace(' ', '%20')}&location={location.replace(' ', '%20')}"
    driver.get(search_url)
    time.sleep(3)
    
    # Scroll down to load jobs
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)
    
    try:
        job_cards = driver.find_elements(By.CSS_SELECTOR, "ul.jobs-search__results-list > li")
        print(f"✅ Found {len(job_cards)} job listings.")
        
        print("\n--- Internship Links ---")
        for i, card in enumerate(job_cards[:10]): # Fetch top 10
            try:
                title_element = card.find_element(By.CSS_SELECTOR, "h3.base-search-card__title")
                company_element = card.find_element(By.CSS_SELECTOR, "h4.base-search-card__subtitle")
                link_element = card.find_element(By.CSS_SELECTOR, "a.base-card__full-link")
                
                title = title_element.text.strip()
                company = company_element.text.strip()
                link = link_element.get_attribute('href')
                
                print(f"{i+1}. {title} @ {company}")
                print(f"   Apply: {link.split('?')[0]}\n")
            except Exception as e:
                pass
                
        print("🎉 Search completed! You can now review these links and apply.")
    except Exception as e:
        print(f"❌ Error finding jobs: {e}")

if __name__ == "__main__":
    search_internships()
