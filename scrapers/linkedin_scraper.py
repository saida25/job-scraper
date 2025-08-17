# scrapers/linkedin_scraper.py
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import pandas as pd
import time

def scrape_linkedin(keyword="python developer", location="remote", max_pages=1):
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    jobs = []
    
    for page in range(max_pages):
        url = f"https://www.linkedin.com/jobs/search/?keywords={keyword.replace(' ', '%20')}&location={location.replace(' ', '%20')}&start={page * 25}"
        driver.get(url)
        time.sleep(3)
        
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)
        
        soup = BeautifulSoup(driver.page_source, 'html.parser')
        job_listings = soup.find_all('div', class_='base-card')
        
        for job in job_listings:
            title = job.find('h3', class_='base-search-card__title').text.strip()
            company = job.find('h4', class_='base-search-card__subtitle').text.strip()
            location_tag = job.find('span', class_='job-search-card__location')
            job_location = location_tag.text.strip() if location_tag else "N/A"
            
            jobs.append({
                "Title": title,
                "Company": company,
                "Location": job_location,
                "Source": "LinkedIn"
            })
    
    driver.quit()
    return pd.DataFrame(jobs)
