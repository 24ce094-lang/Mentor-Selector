import asyncio
import json
import re
from urllib.parse import urljoin
from datetime import datetime
from bs4 import BeautifulSoup
import requests
from playwright.async_api import async_playwright

from src.common.logger import get_logger

logger = get_logger(__name__)

URL = "https://homecse.iitd.ac.in/faculty/"


def clean(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "")).strip()


def estimate_experience(designation: str) -> str:
    if not designation:
        return ""
    d = designation.lower()
    if "professor" in d and "assistant" not in d and "associate" not in d:
        return "15+ Years"
    elif "associate" in d:
        return "8+ Years"
    elif "assistant" in d:
        return "3+ Years"
    return ""


async def _scrape_iitd() -> list:
    records = []

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        logger.info(f"Fetching IITD faculty page: {URL}")

        # Try requests first (some pages block headless browsers)
        try:
            resp = requests.get(URL, timeout=20)
            resp.raise_for_status()
            html = resp.text
            soup = BeautifulSoup(html, "lxml")
            logger.info("Fetched IITD page via requests")
        except Exception:
            # Fallback to Playwright when requests fails or page requires JS
            await page.goto(URL, timeout=120000)
            await page.wait_for_timeout(3000)
            html = await page.content()
            soup = BeautifulSoup(html, "lxml")

        # Collect candidate profile links using multiple heuristics
        links = soup.find_all("a", href=True)

        profile_urls = set()
        for link in links:
            href = link["href"]
            if not href:
                continue
            href_l = href.lower()
            if any(x in href_l for x in ["/team/", "/people/", "/faculty/", "/profile", "/person", "~", "mailto:"]):
                full_url = urljoin(URL, href)
                profile_urls.add(full_url)

        # Additional heuristics: look for elements or classes that contain 'faculty' or 'staff'
        if not profile_urls:
            for div in soup.find_all(True, attrs={"class": True}):
                cls = " ".join(div.get("class") or [])
                if "faculty" in cls.lower() or "staff" in cls.lower() or "person" in cls.lower():
                    # try to extract name and email from this block
                    block_text = div.get_text(" ")
                    email_match = re.search(r"[a-zA-Z0-9._-]+@(?:cse\.)?iitd\.ac\.in", block_text)
                    email = email_match.group(0) if email_match else ""
                    # find first heading inside
                    name_tag = div.find(["h2", "h3", "h4"]) or div.find("b")
                    name = clean(name_tag.get_text()) if name_tag else None
                    if name:
                        records.append({
                            "name": name,
                            "profileUrl": URL,
                            "institution": "IIT Delhi",
                            "domain": "Computer Science",
                            "expertise": ["Computer Science"],
                            "email": email,
                            "designation": "Faculty",
                            "experience": estimate_experience("Faculty"),
                            "bio": f"Faculty at IIT Delhi. Faculty",
                            "source": "iitd_scraper",
                            "scrapedAt": datetime.now().isoformat()
                        })

        # Email-driven fallback: locate IITD emails and infer nearby names
        if not records:
            page_text = soup.get_text(" \n ")
            emails = set(re.findall(r"[a-zA-Z0-9._-]+@(?:cse\.)?iitd\.ac\.in", page_text))
            for em in emails:
                # try to find the element that contains the email
                elem = soup.find(string=re.compile(re.escape(em)))
                name = None
                if elem:
                    parent = elem.parent
                    # search for heading tags in parent
                    heading = parent.find(["h2", "h3", "h4"]) if parent else None
                    if heading:
                        name = clean(heading.get_text())
                    else:
                        # try previous siblings for names
                        sib = parent.previous_sibling if parent else None
                        if sib and hasattr(sib, 'get_text'):
                            candidate = clean(sib.get_text())
                            if len(candidate.split()) <= 5 and any(c.isalpha() for c in candidate):
                                name = candidate
                if not name:
                    # fallback: derive name from email local-part
                    local = em.split("@")[0]
                    name = " ".join([p.capitalize() for p in re.split(r'[._-]', local)])

                records.append({
                    "name": name,
                    "profileUrl": URL,
                    "institution": "IIT Delhi",
                    "domain": "Computer Science",
                    "expertise": ["Computer Science"],
                    "email": em,
                    "designation": "Faculty",
                    "experience": estimate_experience("Faculty"),
                    "bio": f"Faculty at IIT Delhi. Faculty",
                    "source": "iitd_scraper",
                    "scrapedAt": datetime.now().isoformat()
                })

        # Visit each profile page
        for profile_url in profile_urls:
            try:
                await page.goto(profile_url, timeout=60000)
                await page.wait_for_timeout(1500)

                profile_html = await page.content()
                profile_soup = BeautifulSoup(profile_html, "lxml")

                full_text = profile_soup.get_text(" ")

                name_tag = profile_soup.find("h2")
                name = clean(name_tag.get_text()) if name_tag else ""

                email_match = re.search(r"[a-zA-Z0-9._-]+@(?:cse\.)?iitd\.ac\.in", full_text)
                email = email_match.group(0) if email_match else ""

                designation = ""
                if re.search(r"Assistant Professor", full_text, re.I):
                    designation = "Assistant Professor"
                elif re.search(r"Associate Professor", full_text, re.I):
                    designation = "Associate Professor"
                elif re.search(r"Professor", full_text, re.I):
                    designation = "Professor"
                elif re.search(r"Head", full_text, re.I):
                    designation = "Professor"
                else:
                    designation = "Faculty"

                if name:
                    records.append({
                        "name": name,
                        "profileUrl": profile_url,
                        "institution": "IIT Delhi",
                        "domain": "Computer Science",
                        "expertise": ["Computer Science"],
                        "email": email,
                        "designation": designation,
                        "experience": estimate_experience(designation),
                        "bio": f"Faculty at IIT Delhi. {designation}",
                        "source": "iitd_scraper",
                        "scrapedAt": datetime.now().isoformat()
                    })

            except Exception:
                continue

        await browser.close()

    logger.info(f"Successfully scraped {len(records)} faculty members from IITD")
    return records


def run() -> list:
    try:
        return asyncio.run(_scrape_iitd())
    except Exception as e:
        logger.error(f"Error running IITD scraper: {e}")
        return []
