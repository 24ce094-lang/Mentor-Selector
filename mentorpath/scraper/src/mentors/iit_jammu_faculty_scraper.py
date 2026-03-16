from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import json
import time

URL = "https://iitjammu.ac.in/faculty"

def scrape_iit_jammu():
    print("Scraping IIT Jammu Faculty...")

    options = Options()
    options.add_argument("--headless=new")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    driver.get(URL)

    wait = WebDriverWait(driver, 20)
    wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

    time.sleep(5)
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(3)

    faculty_data = []

    faculty_links = driver.find_elements(By.XPATH, "//a[contains(@href,'/faculty/') and .//h4]")
    print(f"Found {len(faculty_links)} faculty profile cards")

    for link in faculty_links:
        try:
            name = link.find_element(By.TAG_NAME, "h4").text.strip()
            designation = link.find_element(By.TAG_NAME, "p").text.strip()
            profile_url = link.get_attribute("href")

            faculty_data.append({
                "name": name,
                "designation": designation,
                "profile_url": profile_url,
                "institution": "IIT Jammu",
                "source": "scraped"
            })

        except Exception:
            continue

    print(f"Extracted {len(faculty_data)} faculty members")
    with open("iit_jammu_faculty.json", "w", encoding="utf-8") as f:
        json.dump(faculty_data, f, indent=4, ensure_ascii=False)

    print("Saved to iit_jammu_faculty.json")
    driver.quit()
    return faculty_data


def run():
    """Run the IIT Jammu scraper."""
    return scrape_iit_jammu()


if __name__ == "__main__":
    scrape_iit_jammu()
