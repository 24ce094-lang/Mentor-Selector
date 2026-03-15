"""
IIT Roorkee Faculty Scraper
Scrapes faculty information from IIT Roorkee Computer Science and Engineering Department
"""

import asyncio
import json
import re
from datetime import datetime
from urllib.parse import urljoin

from bs4 import BeautifulSoup
import requests
from playwright.async_api import async_playwright

from src.common.logger import get_logger

logger = get_logger(__name__)

# Official IIT Roorkee CSE Faculty Page
URL = "https://iitr.ac.in/Departments/Computer%20Science%20and%20Engineering%20Department/People/Faculty/index.html"
BASE = "https://iitr.ac.in"

DOMAIN_KEYWORDS = {
    "Data Science": ["data science", "data analytics", "big data", "data mining"],
    "AI/ML": ["machine learning", "deep learning", "artificial intelligence", "nlp", "computer vision", "pattern recognition"],
    "Security": ["security", "cryptography", "network security", "privacy", "blockchain"],
    "Systems": ["operating systems", "distributed systems", "networks", "databases", "cloud computing", "iot"],
    "Theory": ["algorithms", "complexity", "formal methods", "graph theory", "theoretical computer science"],
    "Software Engineering": ["software engineering", "program analysis", "software testing", "software architecture"]
}

def clean(text: str) -> str:
    """Normalize whitespace."""
    return re.sub(r"\s+", " ", (text or "")).strip()

def classify_domain(text: str):
    """Classify domain using keyword matching."""
    text_l = (text or "").lower()
    matches = []

    for domain, keywords in DOMAIN_KEYWORDS.items():
        for kw in keywords:
            if kw in text_l:
                matches.append(domain)
                break

    if not matches:
        return "Computer Science", ["Computer Science"]

    return matches[0], matches

def estimate_experience(designation: str) -> str:
    """Estimate experience based on academic designation."""
    d = (designation or "").lower()
    if "assistant professor" in d:
        return "3+ Years"
    if "associate professor" in d:
        return "8+ Years"
    if "professor" in d:
        return "15+ Years"
    return ""

async def scrape_iitr_profile(page, profile_url: str):
    """
    Scrape individual faculty profile page for detailed info.
    """
    try:
        # Navigate with a generous timeout as IITR servers can be slow
        await page.goto(profile_url, wait_until="domcontentloaded", timeout=45000)
        content = await page.content()
        soup = BeautifulSoup(content, "lxml")
        
        full_text = soup.get_text(" ")
        
        # Email Extraction (IITR specific patterns)
        email_match = re.search(r"[A-Za-z0-9._%+-]+@(?:cs\.)?iitr\.ac\.in", full_text, re.I)
        email = email_match.group(0) if email_match else ""

        # Designation Extraction
        designation = "Faculty"
        if re.search(r"Assistant Professor", full_text, re.I):
            designation = "Assistant Professor"
        elif re.search(r"Associate Professor", full_text, re.I):
            designation = "Associate Professor"
        elif re.search(r"\bProfessor\b", full_text, re.I):
            designation = "Professor"

        return {
            "email": email,
            "designation": designation,
            "full_text": full_text
        }
    except Exception as e:
        logger.error(f"Failed to scrape profile {profile_url}: {e}")
        return None

async def scrape_iitr():
    """
    Main logic: Find profile links on listing page, then deep-scrape each.
    """
    records = []
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        # Use a realistic User-Agent to prevent getting blocked
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = await context.new_page()

        logger.info(f"Starting IIT Roorkee scrape at: {URL}")

        try:
            await page.goto(URL, wait_until="networkidle", timeout=60000)
            html = await page.content()
            soup = BeautifulSoup(html, "lxml")
            
            # Step 1: Identify Profile Links
            # IITR CSE faculty links usually follow 'People/Faculty/Name.html'
            profile_links = []
            for a in soup.find_all('a', href=True):
                href = a['href']
                if 'People/Faculty/' in href and not href.endswith('index.html'):
                    full_url = urljoin(BASE, href)
                    name = clean(a.get_text())
                    
                    # Ensure we have a valid name and not just 'Read More' or an image link
                    if len(name) > 3 and full_url not in [l['url'] for l in profile_links]:
                        profile_links.append({"name": name, "url": full_url})

            logger.info(f"Found {len(profile_links)} potential faculty profiles.")

            # Step 2: Deep Scrape each profile
            for p_link in profile_links:
                logger.info(f"Scraping detailed info for: {p_link['name']}")
                
                details = await scrape_iitr_profile(page, p_link['url'])
                
                # We prioritize records that have an email (real faculty)
                if details and details['email']:
                    primary_domain, expertise_list = classify_domain(details['full_text'])
                    
                    records.append({
                        "name": p_link["name"],
                        "profileUrl": p_link["url"],
                        "institution": "IIT Roorkee",
                        "domain": primary_domain,
                        "expertise": expertise_list,
                        "email": details["email"],
                        "designation": details["designation"],
                        "experience": estimate_experience(details["designation"]),
                        "bio": f"Faculty at IIT Roorkee. Specialized in {primary_domain}.",
                        "image": "",
                        "source": "iitr_scraper",
                        "scrapedAt": datetime.now().isoformat()
                    })
                
                # Small sleep to be respectful to the server
                await asyncio.sleep(1)

        except Exception as e:
            logger.error(f"Error during IIT Roorkee main loop: {e}")
        
        await browser.close()

    logger.info(f"Successfully collected {len(records)} faculty records for IIT Roorkee.")
    return records

def run():
    """Entry point for orchestrator."""
    try:
        return asyncio.run(scrape_iitr())
    except Exception as e:
        logger.error(f"IIT Roorkee Run Error: {e}")
        return []

if __name__ == "__main__":
    data = run()
    print(json.dumps(data, indent=2))