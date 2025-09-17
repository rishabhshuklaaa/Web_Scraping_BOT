import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import pandas as pd

# --- Configuration ---
CATEGORIES_TO_SCRAPE = ['Engineering', 'Science', 'Commerce', 'Education']
HOMEPAGE_URL = 'https://jobyaari.com/'

# --- Selenium Setup ---
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

all_job_data = []

try:
    for category in CATEGORIES_TO_SCRAPE:
        print(f"\n--- Starting category: {category} ---")
        driver.get(HOMEPAGE_URL)
        
        try:
            print("Looking for the category button...")
            wait = WebDriverWait(driver, 10)
            category_button = wait.until(
                EC.element_to_be_clickable((By.LINK_TEXT, category))
            )
            
            print("Found it! Clicking the button...")
            driver.execute_script("arguments[0].click();", category_button)
            
            print("Waiting for jobs to load...")
            time.sleep(5)
            
            html_content = driver.page_source
            soup = BeautifulSoup(html_content, 'html.parser')
            
            # Find all the main containers for each job post
            job_cards = soup.find_all('div', class_='drop-card-header')
            
            if job_cards:
                print(f"Found {len(job_cards)} jobs in {category}. Extracting details...")
                for card in job_cards:
                    # Find the <span> tag for the title
                    title_tag = card.find('span')
                    # Find the <a> tag for the URL
                    link_tag = card.find('a')
                    
                    # Extract the data if both tags were found
                    if title_tag and link_tag:
                        job_title = title_tag.text.strip()
                        job_url = link_tag['href']
                        
                        # We only want real job titles, not placeholders
                        if job_title and job_title != "Unlock Now":
                            all_job_data.append({
                                'Title': job_title,
                                'URL': job_url,
                                'Category': category
                            })
            else:
                print(f"No jobs found for {category}.")

        except Exception as e:
            print(f"Could not process category {category}. Error: {e}")
            continue

finally:
    print("\n--- Scraping Finished ---")
    driver.quit()

# --- Saving All Data ---
if all_job_data:
    df = pd.DataFrame(all_job_data)
    df.to_csv('jobyaari_all_jobs.csv', index=False)
    print(f"\nSuccessfully saved {len(all_job_data)} total jobs with real titles to jobyaari_all_jobs.csv!")
else:
    print("\nNo valid job data was collected.")