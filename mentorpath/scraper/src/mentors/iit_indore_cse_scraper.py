from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import json

URL = "https://cse.iiti.ac.in/faculty.php"

def scrape_iit_indore_cse():
    print("Scraping IIT Indore CSE Faculty...")

    options = Options()
    options.add_argument("--headless")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    driver.get(URL)

    wait = WebDriverWait(driver, 20)
    wait.until(EC.presence_of_element_located((By.CLASS_NAME, "cardnew")))

    faculty_data = []

    cards = driver.find_elements(By.CLASS_NAME, "cardnew")
    print(f"Found {len(cards)} faculty cards")

    for card in cards:
        try:
            name = card.find_element(By.TAG_NAME, "h3").text.strip()
            designation = card.find_element(By.TAG_NAME, "span").text.strip()
            link = card.find_element(By.TAG_NAME, "a").get_attribute("href")

            faculty_data.append({
                "name": name,
                "designation": designation,
                "profile_url": link,
                "institution": "IIT Indore",
                "source": "scraped"
            })

        except Exception as e:
            print("Skipping one card:", e)
            continue

    print(f"Extracted {len(faculty_data)} faculty members")
    with open("iit_indore_cse_faculty.json", "w", encoding="utf-8") as f:
        json.dump(faculty_data, f, indent=4, ensure_ascii=False)

    print("Saved to iit_indore_cse_faculty.json")
    driver.quit()
    return faculty_data


def run():
    """Run the IIT Indore CSE scraper."""
    return scrape_iit_indore_cse()


if __name__ == "__main__":
    scrape_iit_indore_cse()
