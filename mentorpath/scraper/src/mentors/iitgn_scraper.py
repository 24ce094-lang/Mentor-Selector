import requests
from bs4 import BeautifulSoup
import json
from urllib.parse import urljoin

BASE_URL = "https://iitgn.ac.in"
URL = "https://iitgn.ac.in/faculty/cse"

headers = {"User-Agent": "Mozilla/5.0"}


def scrape_iitgn():
    print("Scraping IIT Gandhinagar Faculty...")

    faculty = []

    try:
        resp = requests.get(URL, headers=headers, timeout=30)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        links = soup.find_all("a", href=True)

        for link in links:
            href = link["href"]

            if "/faculty/" in href and href != "/faculty/cse":
                profile_url = urljoin(BASE_URL, href)
                name = link.get_text(strip=True)

                if len(name) < 3:
                    continue

                faculty.append({
                    "institution": "IIT Gandhinagar",
                    "name": name,
                    "designation": "",
                    "domain": "Computer Science",
                    "expertise": [],
                    "email": "",
                    "image": "",
                    "profile_url": profile_url,
                    "source": "scraped"
                })

    except Exception as e:
        print("Error:", e)

    with open("iitgn_faculty.json", "w", encoding="utf-8") as f:
        json.dump(faculty, f, indent=2, ensure_ascii=False)

    return faculty


def run():
    """Run scraper."""
    return scrape_iitgn()


if __name__ == "__main__":
    scrape_iitgn()
