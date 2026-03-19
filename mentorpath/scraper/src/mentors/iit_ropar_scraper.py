import requests
from bs4 import BeautifulSoup
import json
from urllib.parse import urljoin

URL = "https://www.iitrpr.ac.in/saide/faculty.php"
BASE_URL = "https://www.iitrpr.ac.in"

headers = {"User-Agent": "Mozilla/5.0"}

def scrape_iit_ropar():
    print("Scraping IIT Ropar Faculty...")

    faculty = []

    try:
        resp = requests.get(URL, headers=headers, timeout=30)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        cards = soup.find_all("div", class_="card")

        print(f"Found {len(cards)} cards")

        for card in cards:
            try:
                texts = card.get_text("\n").strip().split("\n")
                texts = [t.strip() for t in texts if t.strip()]

                if not texts:
                    continue

                name = texts[0]
                designation = texts[1] if len(texts) > 1 else ""

                email = ""
                email_tag = card.find("a", href=True)
                if email_tag and "mailto:" in email_tag["href"]:
                    email = email_tag["href"].replace("mailto:", "")

                image = ""
                img = card.find("img")
                if img:
                    image = urljoin(BASE_URL, img.get("src", ""))

                faculty.append({
                    "institution": "IIT Ropar",
                    "name": name,
                    "designation": designation,
                    "domain": "AI & Data Engineering",
                    "expertise": [],
                    "email": email,
                    "image": image,
                    "profile_url": "",
                    "source": "scraped"
                })

            except Exception:
                continue

    except Exception as e:
        print("Error:", e)

    with open("iit_ropar_faculty.json", "w", encoding="utf-8") as f:
        json.dump(faculty, f, indent=2, ensure_ascii=False)

    return faculty


def run():
    """Run the IIT Ropar scraper."""
    return scrape_iit_ropar()


if __name__ == "__main__":
    scrape_iit_ropar()
