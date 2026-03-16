import requests
from bs4 import BeautifulSoup
import json
from urllib.parse import urljoin

URL = "https://www.iitrpr.ac.in/saide/faculty.php"
BASE_URL = "https://www.iitrpr.ac.in"

headers = {"User-Agent": "Mozilla/5.0"}

def scrape_iit_ropar():
    print("Scraping IIT Ropar SAIDE Faculty...")
    response = requests.get(URL, headers=headers, timeout=30)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    faculty_data = []

    cards = soup.find_all("div", class_="card")
    print("Found", len(cards), "faculty cards")

    for card in cards:
        try:
            name = ""
            designation = ""
            email = ""
            image = ""

            texts = card.get_text(separator="\n").strip().split("\n")
            texts = [t.strip() for t in texts if t.strip()]

            if len(texts) >= 1:
                name = texts[0]
            if len(texts) >= 2:
                designation = texts[1]

            email_tag = card.find("a", href=True)
            if email_tag and "mailto:" in email_tag["href"]:
                email = email_tag["href"].replace("mailto:", "")

            img_tag = card.find("img")
            if img_tag and img_tag.get("src"):
                image = urljoin(BASE_URL, img_tag["src"])

            if name and ("Dr." in name or "Prof" in name or "Prof." in name):
                faculty_data.append({
                    "institution": "IIT Ropar",
                    "name": name,
                    "designation": designation,
                    "email": email,
                    "image": image,
                    "domain": "AI & Data Engineering",
                    "source": "scraped"
                })

        except Exception as e:
            print("Error:", e)

    print("Extracted", len(faculty_data), "faculty members")
    with open("iit_ropar_faculty.json", "w", encoding="utf-8") as f:
        json.dump(faculty_data, f, indent=4, ensure_ascii=False)

    print("Saved to iit_ropar_faculty.json")
    return faculty_data


def run():
    """Run the IIT Ropar scraper."""
    return scrape_iit_ropar()


if __name__ == "__main__":
    scrape_iit_ropar()
