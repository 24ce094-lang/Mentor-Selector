import requests
from bs4 import BeautifulSoup
import json
from urllib.parse import urljoin

URL = "https://www.cse.iitk.ac.in/pages/Faculty.html"
BASE_URL = "https://www.cse.iitk.ac.in"

headers = {"User-Agent": "Mozilla/5.0"}

def scrape_iit_kanpur():
    print("Scraping IIT Kanpur Mentors...")
    faculty = []

    try:
        resp = requests.get(URL, headers=headers, timeout=30)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        # ✅ Correct selector
        cards = soup.select("div.team-grid")

        print(f"Found {len(cards)} mentor cards")

        for c in cards:
            try:
                # Name
                name = c.find("h5").get_text(strip=True)

                # Username
                username_tag = c.find("h6")
                username = username_tag.get_text(strip=True) if username_tag else ""

                # All <p> tags
                p_tags = c.find_all("p")

                designation = p_tags[0].get_text(strip=True) if len(p_tags) > 0 else ""

                # Remaining paragraphs = expertise
                expertise = [p.get_text(strip=True) for p in p_tags[1:]]

                # Image
                img_tag = c.find("img")
                image = urljoin(BASE_URL, img_tag["src"]) if img_tag else ""

                # Profile URL (parent <a>)
                parent_a = c.find_parent("a")
                profile_url = urljoin(BASE_URL, parent_a["href"]) if parent_a else ""

                faculty.append({
                    "institution": "IIT Kanpur",
                    "name": name,
                    "username": username,
                    "designation": designation,
                    "domain": "Computer Science",
                    "expertise": expertise,
                    "email": "",
                    "image": image,
                    "profile_url": profile_url,
                    "source": "scraped"
                })

            except Exception as e:
                print("Error parsing card:", e)
                continue

    except Exception as e:
        print("Error:", e)

    print(f"Extracted {len(faculty)} mentors")

    with open("iit_kanpur_faculty.json", "w", encoding="utf-8") as f:
        json.dump(faculty, f, indent=2, ensure_ascii=False)

    return faculty


def run():
    """Run the IIT Kanpur scraper."""
    return scrape_iit_kanpur()


if __name__ == "__main__":
    scrape_iit_kanpur()