"""
IIT Gandhinagar Faculty Scraper

Scrapes faculty information from
IIT Gandhinagar Computer Science Engineering faculty pages
"""

import asyncio
import json
import re
import time
from datetime import datetime
from urllib.parse import urljoin

from bs4 import BeautifulSoup
import requests
from playwright.async_api import async_playwright

from src.common.logger import get_logger

logger = get_logger(__name__)

# IIT Gandhinagar CSE Faculty Page
BASE_URL = "https://iitgn.ac.in"
DEPT_URL = "https://iitgn.ac.in/faculty/cse"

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
    """Estimate experience from designation."""
    d = (designation or "").lower()
    if "assistant professor" in d:
        return "3+ Years"
    if "associate professor" in d:
        return "8+ Years"
    if "professor" in d:
        return "15+ Years"
    return ""


async def scrape_iitgn():
    """
    Main scraping logic for IIT Gandhinagar faculty.
    """
    records = []

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }

    logger.info(f"Fetching IIT Gandhinagar CSE faculty page: {DEPT_URL}")

    # Step 1: Get department page and find faculty profile links
    faculty_profiles = []
    try:
        response = requests.get(DEPT_URL, headers=headers, timeout=20)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        # Find faculty profile links
        for link in soup.find_all("a", href=True):
            href = link["href"]
            if "/faculty/" in href and href != "/faculty/cse":
                full_link = BASE_URL + href if href.startswith("/") else href
                faculty_profiles.append(full_link)

        faculty_profiles = list(set(faculty_profiles))
        logger.info(f"Found {len(faculty_profiles)} faculty profile links")
    except Exception as e:
        logger.error(f"Failed to fetch IIT Gandhinagar department page: {e}")
        return []

    seen = set()

    # Step 2: Visit each profile and extract data
    for profile_url in faculty_profiles:
        try:
            logger.debug(f"Scraping profile: {profile_url}")
            
            resp = requests.get(profile_url, headers=headers, timeout=15)
            resp.raise_for_status()
            soup = BeautifulSoup(resp.text, "html.parser")

            # Extract name (from h1 or title)
            name = ""
            h1_tag = soup.find("h1")
            if h1_tag:
                name = clean(h1_tag.get_text())
            
            if not name:
                title_tag = soup.find("title")
                if title_tag:
                    name = clean(title_tag.get_text())

            if not name:
                # Fallback to filename/URL
                name = profile_url.rstrip('/').split('/')[-1].replace('-', ' ').replace('_', ' ')
                name = clean(name)

            if not name or len(name) < 2:
                continue

            if name in seen:
                continue
            seen.add(name)

            # Extract bio/description
            bio = ""
            paragraphs = soup.find_all("p")
            if paragraphs:
                bio = clean(paragraphs[0].get_text())

            # Extract email (if available)
            email = ""
            email_match = re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", soup.get_text())
            if email_match:
                email = email_match.group(0)

            # Extract designation
            designation = "Faculty"
            page_text = soup.get_text(' ')
            if re.search(r"assistant professor", page_text, re.I):
                designation = "Assistant Professor"
            elif re.search(r"associate professor", page_text, re.I):
                designation = "Associate Professor"
            elif re.search(r"\bprofessor\b", page_text, re.I):
                designation = "Professor"

            experience = estimate_experience(designation)
            primary_domain, expertise_list = classify_domain(bio + " " + page_text)

            records.append({
                "name": name,
                "profileUrl": profile_url,
                "institution": "IIT Gandhinagar",
                "domain": primary_domain,
                "expertise": expertise_list,
                "email": email,
                "designation": designation,
                "experience": experience,
                "bio": bio if bio else f"Faculty at IIT Gandhinagar. {designation}",
                "image": "",
                "source": "iitgn_scraper",
                "scrapedAt": datetime.now().isoformat()
            })

            # Small delay to avoid hammering server
            time.sleep(0.5)

        except Exception as e:
            logger.debug(f"Error scraping profile {profile_url}: {e}")
            continue

    logger.info(f"Successfully scraped {len(records)} faculty from IIT Gandhinagar")
    return records


def run():
    """Run scraper."""
    try:
        return asyncio.run(scrape_iitgn())
    except Exception as e:
        logger.error(f"Error in IIT Gandhinagar scraper: {e}")
        return []


if __name__ == "__main__":
    data = run()
    print(json.dumps(data, indent=2))
