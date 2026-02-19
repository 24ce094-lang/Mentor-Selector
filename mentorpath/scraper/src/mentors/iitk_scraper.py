import requests
import re
import json
from datetime import datetime
from bs4 import BeautifulSoup

from src.common.logger import get_logger

logger = get_logger(__name__)

URL = "https://www.cse.iitk.ac.in/pages/Faculty.html"

DOMAIN_KEYWORDS = {
    "Data Science": [
        "data science", "data mining", "data analysis", "data analytics",
        "machine learning", "bayesian", "statistics"
    ],
    "AI/ML": [
        "machine learning", "artificial intelligence", "deep learning",
        "neural", "vision", "natural language", "reinforcement"
    ],
    "Security": [
        "security", "cryptography", "hardware security", "secure"
    ],
    "Systems": [
        "systems", "operating systems", "distributed", "networks",
        "cloud", "storage", "virtualization"
    ],
    "Theory": [
        "algorithm", "complexity", "theoretical", "computational"
    ],
    "Software Engineering": [
        "software", "programming", "compiler", "software engineering"
    ]
}


def clean(text):
    return re.sub(r"\s+", " ", (text or "")).strip()


def classify_domain(text):
    text_l = (text or "").lower()
    matched = []
    for domain, kws in DOMAIN_KEYWORDS.items():
        for kw in kws:
            if kw in text_l:
                matched.append(domain)
                break
    if not matched:
        return "Computer Science", ["Computer Science"]
    return matched[0], matched


def estimate_experience(designation):
    desig = (designation or "").lower()
    if "assistant professor" in desig:
        return "3+ Years"
    if "associate professor" in desig:
        return "8+ Years"
    if "professor" in desig:
        return "15+ Years"
    return ""


def parse_faculty_list(html):
    soup = BeautifulSoup(html, "lxml")
    text = soup.get_text("\n")

    lines = [l.strip() for l in text.split("\n") if l.strip()]

    records = []
    for line in lines:
        match = re.match(r"^([A-Za-z\s\.]+)\s*\(([^)]+)\)\s*(.*)$", line)
        if not match:
            continue

        name = clean(match.group(1))
        username = match.group(2).strip()
        rest = match.group(3).strip()

        email = f"{username}@cse.iitk.ac.in"

        desig_match = re.match(r"(Assistant Professor|Associate Professor|Professor)", rest, re.I)
        designation = desig_match.group(1) if desig_match else ""

        research_text = rest

        primary_domain, expertise = classify_domain(research_text)

        experience = estimate_experience(designation)

        records.append({
            "name": name,
            "profileUrl": URL,
            "institution": "IIT Kanpur",
            "domain": primary_domain,
            "expertise": expertise,
            "email": email,
            "designation": designation,
            "experience": experience,
            "bio": f"{designation} at IIT Kanpur",
            "source": "iitk_scraper",
            "scrapedAt": datetime.now().isoformat()
        })

    return records


def run():
    try:
        resp = requests.get(URL, timeout=30)
        resp.raise_for_status()
    except Exception as e:
        logger.error(f"Error fetching IITK page: {e}")
        return []

    faculty_data = parse_faculty_list(resp.text)
    logger.info(f"Successfully parsed {len(faculty_data)} faculty from IITK")
    return faculty_data
