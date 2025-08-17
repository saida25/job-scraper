from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time

def scrape_indeed(keyword="python developer", location="remote", max_pages=1):
    base_url = "https://www.indeed.com"
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    jobs = []
    
    for page in range(max_pages):
        url = f"{base_url}/jobs?q={keyword.replace(' ', '+')}&l={location.replace(' ', '+')}&start={page * 10}"
        driver.get(url)
        time.sleep(3)  # Allow page to load
        
        soup = BeautifulSoup(driver.page_source, 'html.parser')
        job_cards = soup.find_all('div', class_='job_seen_beacon')
        
        for job in job_cards:
            title = job.find('h2', class_='jobTitle').text.strip()
            company = job.find('span', class_='companyName').text.strip()
            location_tag = job.find('div', class_='companyLocation')
            job_location = location_tag.text.strip() if location_tag else "N/A"
            
            jobs.append({
                "Title": title,
                "Company": company,
                "Location": job_location,
                "Source": "Indeed"
            })
    
    driver.quit()
    return pd.DataFrame(jobs)