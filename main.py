from scrapers.indeed_scraper import scrape_indeed
from scrapers.linkedin_scraper import scrape_linkedin
import pandas as pd
import os

def main():
    keyword = input("Enter job keyword (e.g., 'python developer'): ")
    location = input("Enter location (e.g., 'remote'): ")
    pages = int(input("How many pages to scrape? (1-5 recommended): "))
    
    print("\n🔍 Scraping Indeed...")
    indeed_df = scrape_indeed(keyword, location, pages)
    
    print("🔍 Scraping LinkedIn...")
    linkedin_df = scrape_linkedin(keyword, location, pages)
    
    # Combine results
    all_jobs = pd.concat([indeed_df, linkedin_df], ignore_index=True)
    
    # Save to CSV
    os.makedirs("outputs", exist_ok=True)
    filename = f"outputs/{keyword.replace(' ', '_')}_jobs.csv"
    all_jobs.to_csv(filename, index=False)
    
    print(f"\n✅ Saved {len(all_jobs)} jobs to {filename}")

if __name__ == "__main__":
    main()