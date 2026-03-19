import json
import re
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

URL = "https://iittp.ac.in/computer-science-engineering-department"
BASE_URL = "https://iittp.ac.in"

headers = {"User-Agent": "Mozilla/5.0"}

DOMAIN_KEYWORDS = {
    "Web Development": ["web", "full stack", "frontend", "backend", "javascript", "react", "node", "django", "flask"],
    "Data Science": ["data science", "data analytics", "data mining", "big data", "statistics"],
    "AI/ML": ["machine learning", "deep learning", "artificial intelligence", "nlp", "computer vision"],
    "Cyber Security": ["security", "cryptography", "privacy", "network security", "blockchain"],
    "Systems": ["operating systems", "distributed", "networks", "database", "cloud", "iot"],
    "Software Engineering": ["software engineering", "testing", "program analysis", "architecture"],
    "Theory": ["algorithms", "complexity", "graph theory", "formal methods"]
}


def _clean(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "")).strip()


def _infer_domain_and_expertise(text: str):
    t = (text or "").lower()
    matches = []
    for domain, kws in DOMAIN_KEYWORDS.items():
        if any(kw in t for kw in kws):
            matches.append(domain)
    if matches:
        return matches[0], matches
    return "Computer Science", []


def _extract_email(text: str) -> str:
    if not text:
        return ""
    m = re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)
    return m.group(0) if m else ""


def scrape_iittp():
    print("Scraping IIT Tirupati Faculty...")

    faculty = []

    try:
        resp = requests.get(URL, headers=headers, timeout=30)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        cards = soup.select("div.single-team")

        print(f"Found {len(cards)} cards")

        for card in cards:
            try:
                name_tag = card.select_one("h4 a")

                if not name_tag:
                    continue

                name = name_tag.get_text(strip=True)
                if len(name) < 3:
                    continue

                profile_url = urljoin(BASE_URL, name_tag.get("href", ""))

                img = card.find("img")
                image = urljoin(BASE_URL, img.get("src", "")) if img else ""

                # Optional enrichment: fetch profile page and infer domain/expertise/email if present
                email = ""
                domain = "Computer Science"
                expertise = []
                if profile_url:
                    try:
                        pr = requests.get(profile_url, headers=headers, timeout=20)
                        if pr.ok:
                            profile_text = _clean(BeautifulSoup(pr.text, "html.parser").get_text(" "))
                            email = _extract_email(profile_text)
                            domain, expertise = _infer_domain_and_expertise(profile_text)
                    except Exception:
                        pass

                faculty.append({
                    "institution": "IIT Tirupati",
                    "name": name,
                    "designation": "",
                    "domain": domain,
                    "expertise": expertise,
                    "email": email,
                    "image": image,
                    "profile_url": profile_url,
                    "source": "scraped"
                })

            except Exception:
                continue

    except Exception as e:
        print("Error:", e)

    # Write JSON snapshot(s) for debugging/backward compatibility
    with open("iittp_faculty.json", "w", encoding="utf-8") as f:
        json.dump(faculty, f, indent=2, ensure_ascii=False)
    with open("iittp_cse_faculty.json", "w", encoding="utf-8") as f:
        json.dump(faculty, f, indent=2, ensure_ascii=False)

    return faculty


def scrape_iittp_cse():
    """Backward-compatible alias."""
    return scrape_iittp()


def run():
    """Run the IIT Tirupati CSE scraper."""
    return scrape_iittp_cse()


if __name__ == "__main__":
    scrape_iittp()
