import json
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

URL = "https://iitr.ac.in/Departments/Computer%20Science%20and%20Engineering%20Department/People/Faculty/index.html"
BASE_URL = "https://iitr.ac.in"

headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}


def scrape_iit_roorkee():
    print("Scraping IIT Roorkee Faculty...")
    faculty = []

    try:
        resp = requests.get(URL, headers=headers, timeout=30)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        rows = soup.select("table tr")

        print(f"Found {len(rows)} rows")

        for row in rows:
            try:
                cols = row.find_all("td")
                if len(cols) < 2:
                    continue

                name = cols[0].get_text(strip=True)
                designation = cols[1].get_text(strip=True)

                if len(name) < 3:
                    continue

                profile_url = ""
                a = row.find("a")
                if a:
                    profile_url = urljoin(BASE_URL, a.get("href", ""))

                faculty.append({
                    "institution": "IIT Roorkee",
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

    except Exception as e:
        print("Error:", e)

    with open("iit_roorkee_faculty.json", "w", encoding="utf-8") as f:
        json.dump(faculty, f, indent=2, ensure_ascii=False)

    return faculty


def run():
    """Run the IIT Roorkee scraper."""
    return scrape_iit_roorkee()


if __name__ == "__main__":
    scrape_iit_roorkee()