import requests
from bs4 import BeautifulSoup
import json
from urllib.parse import urljoin

URL = "https://www.iitism.ac.in/computer-science-and-engineering-faculty"
BASE_URL = "https://www.iitism.ac.in"

headers = {"User-Agent": "Mozilla/5.0"}

def scrape_iitism():
    print("Scraping IIT ISM Faculty...")

    faculty = []

    try:
        resp = requests.get(URL, headers=headers, timeout=30)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        cards = soup.select("#facultyShow div")

        print(f"Found {len(cards)} cards")

        for card in cards:
            name = card.get_text(strip=True)

            if len(name) < 3:
                continue

            faculty.append({
                "institution": "IIT ISM Dhanbad",
                "name": name,
                "designation": "",
                "domain": "Computer Science and Engineering",
                "expertise": [],
                "email": "",
                "image": "",
                "profile_url": "",
                "source": "scraped"
            })

    except Exception as e:
        print("Error:", e)

    with open("iitism_faculty.json", "w", encoding="utf-8") as f:
        json.dump(faculty, f, indent=2, ensure_ascii=False)

    return faculty


def run():
    """Run the IIT ISM Dhanbad scraper."""
    return scrape_iitism()


if __name__ == "__main__":
    scrape_iitism()
