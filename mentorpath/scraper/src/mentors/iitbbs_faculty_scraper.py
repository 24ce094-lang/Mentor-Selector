from playwright.sync_api import sync_playwright
import json
import time

URL = "https://www.iitbbs.ac.in/index.php/faculty-members/"

def scrape_iitbbs():
    with sync_playwright() as p:
        print("Launching browser...")
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        print("Opening page...")
        page.goto(URL, timeout=60000)
        page.wait_for_load_state("networkidle")

        time.sleep(5)
        print("Page title:", page.title())

        faculty_list = []
        rows = page.query_selector_all("table#table1223 tbody tr")
        print(f"Found {len(rows)} faculty rows")

        for row in rows:
            cells = row.query_selector_all("td")
            if len(cells) >= 6:
                name = cells[0].inner_text().strip()
                position = cells[1].inner_text().strip()
                school = cells[2].inner_text().strip()
                contact = cells[3].inner_text().strip()
                email = cells[4].inner_text().strip()
                profile_link_el = cells[5].query_selector("a")
                profile_link = profile_link_el.get_attribute("href") if profile_link_el else ""

                faculty_list.append({
                    "institution": "IIT Bhubaneswar",
                    "name": name,
                    "bio": "",
                    "designation": position,
                    "domain": school,
                    "email": email,
                    "experience": "",
                    "expertise": [],
                    "image": "",
                    "profileUrl": profile_link,
                    "source": "scraped"
                })

        browser.close()
        return faculty_list


def run():
    """Run the IIT Bhubaneswar scraper."""
    return scrape_iitbbs()


if __name__ == "__main__":
    print("Scraping IIT Bhubaneswar Faculty...")
    data = scrape_iitbbs()
    print(f"Extracted {len(data)} faculty members")
    with open("iitbbs_faculty.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    print("Saved to iitbbs_faculty.json")
