import requests
from bs4 import BeautifulSoup
import json
from urllib.parse import urljoin

URL = "https://www.iitk.ac.in/cse/people/faculty"
BASE_URL = "https://www.iitk.ac.in"

headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

def scrape_iit_kanpur():
    print("Scraping IIT Kanpur Faculty...")
    faculty = []
    try:
        resp = requests.get(URL, headers=headers, timeout=30)
        if resp.status_code == 404:
            print("Primary URL failed, trying alternate...")
            resp = requests.get("https://www.iitk.ac.in", headers=headers, timeout=30)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        cards = soup.select(".faculty-card, .person, .staff, article, li") or []
        print(f"Found {len(cards)} potential cards")

        for c in cards:
            try:
                text = c.get_text(separator="\n").strip()
                if not text:
                    continue
                name = text.split("\n")[0].strip()
                if len(name) < 3 or not any(ch.isalpha() for ch in name):
                    continue
                    
                profile_url = ""
                a = c.find("a")
                if a and a.get("href"):
                    profile_url = urljoin(BASE_URL, a["href"])

                image = ""
                img = c.find("img")
                if img and img.get("src"):
                    image = urljoin(BASE_URL, img["src"])

                faculty.append({
                    "institution": "IIT Kanpur",
                    "name": name,
                    "designation": "",
                    "email": "",
                    "image": image,
                    "profile_url": profile_url,
                    "source": "scraped"
                })
            except Exception:
                continue

    except Exception as e:
        print(f"Error scraping IIT Kanpur: {e}")

    print(f"Extracted {len(faculty)} faculty members from IIT Kanpur")
    with open("iit_kanpur_faculty.json", "w", encoding="utf-8") as f:
        json.dump(faculty, f, indent=2, ensure_ascii=False)

    return faculty


def run():
    """Run the IIT Kanpur scraper."""
    return scrape_iit_kanpur()


if __name__ == "__main__":
    scrape_iit_kanpur()
