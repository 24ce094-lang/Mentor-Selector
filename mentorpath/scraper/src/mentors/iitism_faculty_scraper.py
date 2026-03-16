from playwright.sync_api import sync_playwright
import json
import time

URL = "https://www.iitism.ac.in/all-faculty"
BASE_URL = "https://www.iitism.ac.in"

def scrape_iitism():
    with sync_playwright() as p:
        print("Launching browser...")
        browser = p.chromium.launch(headless=False)

        context = browser.new_context(user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64)")
        page = context.new_page()

        print("Opening page...")
        page.goto(URL, timeout=120000, wait_until="domcontentloaded")

        for i in range(5):
            page.mouse.wheel(0, 3000)
            time.sleep(2)

        page.wait_for_selector("#facultyShow", timeout=60000)

        faculty_list = []
        faculty_cards = page.query_selector_all("#facultyShow > div")
        print(f"Found {len(faculty_cards)} faculty cards")

        for card in faculty_cards:
            img_el = card.query_selector("img")
            name_el = card.query_selector("h4, h5, h3")
            designation_el = card.query_selector("p")
            link_el = card.query_selector("a")

            name = name_el.inner_text().strip() if name_el else ""
            designation = designation_el.inner_text().strip() if designation_el else ""

            image_url = ""
            if img_el:
                image_url = img_el.get_attribute("src")
                if image_url and not image_url.startswith("http"):
                    image_url = BASE_URL + image_url

            profile_link = ""
            if link_el:
                profile_link = link_el.get_attribute("href")
                if profile_link and not profile_link.startswith("http"):
                    profile_link = BASE_URL + profile_link

            if name:
                faculty_list.append({
                    "institution": "IIT ISM Dhanbad",
                    "name": name,
                    "bio": "",
                    "designation": designation,
                    "domain": "",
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
    """Run the IIT ISM Dhanbad scraper."""
    return scrape_iitism()


if __name__ == "__main__":
    print("Scraping IIT ISM Faculty...")
    data = scrape_iitism()
    print(f"Extracted {len(data)} faculty members")
    with open("iitism_faculty.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    print("Saved to iitism_faculty.json")
