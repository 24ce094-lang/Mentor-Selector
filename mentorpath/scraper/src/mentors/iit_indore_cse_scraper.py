from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import json

URL = "https://cse.iiti.ac.in/faculty.php"

def scrape_iit_indore():
    print("Scraping IIT Indore Faculty...")

    options = Options()
    options.add_argument("--headless=new")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.get(URL)

    wait = WebDriverWait(driver, 20)
    wait.until(EC.presence_of_element_located((By.CLASS_NAME, "cardnew")))

    faculty = []
    cards = driver.find_elements(By.CLASS_NAME, "cardnew")

    print(f"Found {len(cards)} cards")

    for card in cards:
        try:
            name = card.find_element(By.TAG_NAME, "h3").text.strip()
            designation = card.find_element(By.TAG_NAME, "span").text.strip()
            profile_url = card.find_element(By.TAG_NAME, "a").get_attribute("href")

            faculty.append({
                "institution": "IIT Indore",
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

    driver.quit()

    with open("iit_indore_faculty.json", "w", encoding="utf-8") as f:
        json.dump(faculty, f, indent=2, ensure_ascii=False)

    return faculty


def scrape_iit_indore_cse():
    """Backward-compatible alias used by older orchestration code."""
    return scrape_iit_indore()


def run():
    """Run the IIT Indore CSE scraper."""
    return scrape_iit_indore_cse()


if __name__ == "__main__":
    scrape_iit_indore()
