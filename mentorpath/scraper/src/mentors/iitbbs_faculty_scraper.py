import requests
from bs4 import BeautifulSoup
import json

URL = "https://www.iitbbs.ac.in/index.php/faculty-members/"

headers = {"User-Agent": "Mozilla/5.0"}

def scrape_iitbbs():
    print("Scraping IIT Bhubaneswar Faculty...")

    faculty = []

    try:
        resp = requests.get(URL, headers=headers, timeout=30)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        rows = soup.select("table tbody tr")

        print(f"Found {len(rows)} rows")

        for row in rows:
            cols = row.find_all("td")

            if len(cols) < 5:
                continue

            name = cols[0].get_text(strip=True)
            designation = cols[1].get_text(strip=True)
            domain = cols[2].get_text(strip=True)
            email = cols[4].get_text(strip=True)

            link = row.find("a")
            profile_url = link["href"] if link else ""

            faculty.append({
                "institution": "IIT Bhubaneswar",
                "name": name,
                "designation": designation,
                "domain": domain,
                "expertise": [],
                "email": email,
                "image": "",
                "profile_url": profile_url,
                "source": "scraped"
            })

    except Exception as e:
        print("Error:", e)

    with open("iitbbs_faculty.json", "w", encoding="utf-8") as f:
        json.dump(faculty, f, indent=2, ensure_ascii=False)

    return faculty


def run():
    """Run the IIT Bhubaneswar scraper."""
    return scrape_iitbbs()


if __name__ == "__main__":
    scrape_iitbbs()
