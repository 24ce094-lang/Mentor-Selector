from playwright.sync_api import sync_playwright
import json
import time

URL = "https://iittp.ac.in/computer-science-engineering-department"
BASE_URL = "https://iittp.ac.in"

def scrape_iittp_cse():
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
        faculty_cards = page.query_selector_all("div.single-team")
        print(f"Found {len(faculty_cards)} faculty cards")

        for card in faculty_cards:
            name_el = card.query_selector("div.team-info h4 a")
            img_el = card.query_selector("img")

            if name_el:
                name = name_el.inner_text().strip()
                profile_link = name_el.get_attribute("href")
                if profile_link and not profile_link.startswith("http"):
                    profile_link = BASE_URL + profile_link

                image_url = ""
                if img_el:
                    image_url = img_el.get_attribute("src")
                    if image_url and not image_url.startswith("http"):
                        image_url = BASE_URL + image_url

                faculty_list.append({
                    "institution": "IIT Tirupati",
                    "name": name,
                    "bio": "",
                    "designation": "",
                    "domain": "Computer Science",
                    "email": "",
                    "experience": "",
                    "expertise": [],
                    "image": image_url,
                    "profileUrl": profile_link,
                    "source": "scraped"
                })

        browser.close()
        return faculty_list


def run():
    """Run the IIT Tirupati CSE scraper."""
    return scrape_iittp_cse()


if __name__ == "__main__":
    print("Scraping IIT Tirupati CSE Faculty...")
    data = scrape_iittp_cse()
    print(f"Extracted {len(data)} faculty members")
    with open("iittp_cse_faculty.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    print("Saved to iittp_cse_faculty.json")
