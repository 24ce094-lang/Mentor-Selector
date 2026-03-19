from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import json
import time

URL = "https://iitjammu.ac.in/faculty"

def scrape_iit_jammu():
    print("Scraping IIT Jammu Faculty...")

    options = Options()
    options.add_argument("--headless=new")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.get(URL)

    time.sleep(5)

    faculty = []
    links = driver.find_elements(By.XPATH, "//a[contains(@href,'/faculty/') and .//h4]")

    print(f"Found {len(links)} faculty")

    for link in links:
        try:
            name = link.find_element(By.TAG_NAME, "h4").text.strip()
            designation = link.find_element(By.TAG_NAME, "p").text.strip()
            profile_url = link.get_attribute("href")

            faculty.append({
                "institution": "IIT Jammu",
                "name": name,
                "designation": designation,
                "domain": "Computer Science and Engineering",
                "expertise": [],
                "email": "",
                "image": "",
                "profile_url": profile_url,
                "source": "scraped"
            })

        except Exception:
            continue

    with open("iit_jammu_faculty.json", "w", encoding="utf-8") as f:
        json.dump(faculty, f, indent=2, ensure_ascii=False)

    driver.quit()
    return faculty


def run():
    """Run the IIT Jammu scraper."""
    return scrape_iit_jammu()


if __name__ == "__main__":
    scrape_iit_jammu()
