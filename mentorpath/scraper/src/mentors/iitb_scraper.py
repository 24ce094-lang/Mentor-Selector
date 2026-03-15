"""
IIT Bombay Faculty Scraper

Scrapes faculty information from IIT Bombay CSE department
"""
import asyncio
import json
import re
import sys
from datetime import datetime
from urllib.parse import urljoin
from bs4 import BeautifulSoup
from playwright.async_api import async_playwright
from src.common.logger import get_logger

logger = get_logger(__name__)

URL = "https://www.cse.iitb.ac.in/people/faculty"
BASE = "https://www.cse.iitb.ac.in"

DOMAIN_KEYWORDS = {
    "Data Science": [
        "data science", "data mining", "data analysis", "data analytics",
        "data-driven", "big data"
    ],
    "AI/ML": [
        "machine learning", "deep learning", "artificial intelligence",
        "ai/", "neural network", "neural networks",
        "computer vision", "image processing",
        "natural language processing", "nlp",
        "reinforcement learning", "pattern recognition"
    ],
    "Security": [
        "security", "network security", "system security", "systems security",
        "cryptography", "cryptographic", "privacy",
        "secure", "blockchain", "side-channel", "hardware security"
    ],
    "Systems": [
        "operating systems", "distributed systems", "databases",
        "cloud", "systems", "system software", "networking", "networks",
        "storage", "file systems"
    ],
    "Theory": [
        "algorithms", "complexity", "theory of computation", "theoretical",
        "formal methods", "verification", "model checking",
        "graph theory", "combinatorics", "computational geometry"
    ],
    "Software Engineering": [
        "software engineering", "program analysis", "software testing",
        "program verification", "program synthesis",
        "human-computer interaction", "hci", "empirical software"
    ]
}


def clean(text):
    """Clean whitespace from text."""
    return re.sub(r"\s+", " ", (text or "")).strip()


def classify_domain(text: str):
    """
    Classify research domain based on keywords.
    
    Args:
        text: Research interest text
        
    Returns:
        Tuple of (primary_domain, expertise_list)
    """
    text_l = (text or "").lower()
    matched_domains = []

    for domain, keywords in DOMAIN_KEYWORDS.items():
        for kw in keywords:
            if kw in text_l:
                matched_domains.append(domain)
                break

    if not matched_domains:
        return "Computer Science", ["Computer Science"]

    primary = matched_domains[0]
    return primary, matched_domains


def estimate_experience(joining_year, designation):
    """
    Estimate years of experience.
    
    Args:
        joining_year: Year joined
        designation: Job designation
        
    Returns:
        Experience string
    """
    current_year = datetime.now().year
    
    if joining_year:
        try:
            year = int(joining_year)
            exp = current_year - year
            return f"{exp}+ Years"
        except ValueError:
            pass

    # Fallback based on designation
    desig_lower = (designation or "").lower()
    if "professor" in desig_lower and "assistant" not in desig_lower and "associate" not in desig_lower:
        return "15+ Years"
    if "associate professor" in desig_lower:
        return "8+ Years"
    if "assistant professor" in desig_lower:
        return "3+ Years"
    
    return ""


async def scrape_profile(page, profile_url: str):
    """
    Scrape individual faculty profile.
    
    Args:
        page: Playwright page object
        profile_url: URL of faculty profile
        
    Returns:
        Dictionary with profile information
    """
    try:
        await page.goto(profile_url, wait_until="networkidle", timeout=120000)
        html = await page.content()
    except Exception as e:
        logger.warning(f"Failed to load profile {profile_url}: {e}")
        return {"research_text": "", "email": "", "designation": "", "joining_year": None}

    s = BeautifulSoup(html, "lxml")
    full_text = s.get_text(" ")
    clean_text = clean(full_text)

    # Collect textual lines related to research interests
    text_chunks = []
    for tag in s.find_all(text=True):
        t = clean(tag)
        if not t:
            continue
        tl = t.lower()
        if "research" in tl or "interests" in tl or "area" in tl or "areas" in tl:
            text_chunks.append(t)

    research_text = " ".join(text_chunks)
    
    # Email extraction
    email = ""
    email_match = re.search(r"[A-Za-z0-9._%+-]+@(?:cse\.)?iitb\.ac\.in", full_text, re.I)
    if email_match:
        email = email_match.group(0)

    # Designation extraction
    designation = ""
    if re.search(r"\bAssistant\s+Professor\b", clean_text, re.I):
        designation = "Assistant Professor"
    elif re.search(r"\bAssociate\s+Professor\b", clean_text, re.I):
        designation = "Associate Professor"
    elif re.search(r"\bProfessor\b", clean_text, re.I):
        designation = "Professor"

    # Joining year extraction
    joining_year = None
    join_match = re.search(r"joined.*?(?:in\s+)?(19\d{2}|20\d{2})", clean_text, re.I)
    if join_match:
        joining_year = join_match.group(1)

    return {
        "research_text": research_text,
        "email": email,
        "designation": designation,
        "joining_year": joining_year
    }


async def scrape_iitb():
    """
    Main scraping function for IIT Bombay faculty.
    
    Returns:
        List of faculty records in JSON format
    """
    records = []
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        try:
            logger.info(f"Fetching IITB faculty page: {URL}")
            await page.goto(URL, wait_until="networkidle", timeout=60000)
            rendered_html = await page.content()
        except Exception as e:
            logger.error(f"Failed to fetch IITB page: {e}")
            await browser.close()
            return []

        soup = BeautifulSoup(rendered_html, "lxml")
        
        # State machine for section detection
        container = soup.select_one("div.faculty-page-container")
        if not container:
            container = soup
        
        cards_to_process = []
        all_rows = container.find_all("div", class_="row")
        current_section = "main"

        for r in all_rows:
            txt = r.get_text(" ", strip=True).lower()
            if "visiting faculty" in txt:
                current_section = "visiting"
            elif "former faculty" in txt or "past associations" in txt:
                current_section = "former"
            elif "faculty" in txt and len(txt) < 30:
                current_section = "main"
            
            if current_section == "main":
                found_cards = r.select("div.faculty-card")
                for c in found_cards:
                    a_tag = c.select_one("a[href]")
                    if not a_tag:
                        continue
                    
                    href = a_tag.get("href", "").strip()
                    abs_url = urljoin(BASE, href)
                    
                    # Filter for faculty profiles
                    if not abs_url.startswith("https://www.cse.iitb.ac.in/~"):
                        continue
                    
                    name_elem = c.select_one(".faculty-name")
                    name = clean(name_elem.get_text(" ")) if name_elem else ""
                    
                    if name:
                        cards_to_process.append({
                            "name": name,
                            "profile_url": abs_url
                        })

        # Process collected cards
        unique_urls = set()

        for card in cards_to_process:   
            if card["profile_url"] in unique_urls:
                continue
            unique_urls.add(card["profile_url"])

            # Individual profile logging removed for cleaner output
            profile_info = await scrape_profile(page, card["profile_url"])
            
            research_text = profile_info["research_text"]
            email = profile_info["email"]
            designation = profile_info["designation"]
            joining_year = profile_info["joining_year"]
            
            # Estimate experience
            experience = estimate_experience(joining_year, designation)
            
            # Classify domain
            primary_domain, expertise_list = classify_domain(research_text)

            record = {
                "name": card["name"],
                "profileUrl": card["profile_url"],
                "institution": "IIT Bombay",
                "domain": primary_domain,
                "expertise": expertise_list,
                "email": email,
                "designation": designation,
                "experience": experience,
                "bio": f"Faculty at IIT Bombay. {designation}",
                "image": "",
                "source": "iitb_scraper",
                "scrapedAt": datetime.now().isoformat()
            }
            
            records.append(record)

        await browser.close()

    logger.info(f"Successfully scraped {len(records)} faculty members from IITB")
    return records


def run():
    """
    Run the IITB scraper.
    
    Returns:
        List of scraped records
    """
    try:
        records = asyncio.run(scrape_iitb())
        return records
    except Exception as e:
        logger.error(f"Error in IITB scraper: {e}")
        return []


if __name__ == "__main__":
    records = run()
    print(json.dumps(records, indent=2))
