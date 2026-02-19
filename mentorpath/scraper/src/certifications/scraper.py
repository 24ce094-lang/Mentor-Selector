"""Certification scraper module."""
from typing import List, Dict, Any
from bs4 import BeautifulSoup

from src.common.base_scraper import CertificationScraper
from src.common.logger import get_logger
from src.config.settings import settings

logger = get_logger(__name__)


class CertificationPathScraper(CertificationScraper):
    """Specialized scraper for MentorPath certifications."""
    
    def __init__(self):
        """Initialize with certification base URL."""
        super().__init__()
        self.base_url = settings.certifications_base_url
    
    def scrape(self) -> List[Dict[str, Any]]:
        """
        Scrape all certifications from MentorPath.
        
        Returns:
            List of certification dictionaries
        """
        logger.info(f"Scraping certifications from {self.base_url}")
        certifications = []
        
        try:
            response = self.http_client.get("")
            soup = BeautifulSoup(response.text, "html.parser")
            
            cert_elements = soup.select(".certification-item")
            
            for element in cert_elements:
                try:
                    cert = self.parse_item(str(element))
                    if cert:
                        certifications.append(cert)
                        self.scraped_count += 1
                except Exception as e:
                    logger.error(f"Error parsing certification: {e}")
                    self.error_count += 1
            
        except Exception as e:
            logger.error(f"Error scraping certifications: {e}")
            self.error_count += 1
        
        logger.info(f"Scraped {len(certifications)} certifications")
        return certifications
    
    def parse_item(self, html: str) -> Dict[str, Any]:
        """
        Parse individual certification from HTML.
        
        Args:
            html: HTML string of certification element
            
        Returns:
            Dictionary with certification data
        """
        soup = BeautifulSoup(html, "html.parser")
        
        cert = {
            "name": self.parser.extract_text(soup.select_one(".cert-name")),
            "issuer": self.parser.extract_text(soup.select_one(".cert-issuer")),
            "description": self.parser.extract_text(soup.select_one(".cert-description")),
            "duration": self.parser.extract_text(soup.select_one(".cert-duration")),
            "cost": self.parser.extract_text(soup.select_one(".cert-cost")),
            "difficulty": self.parser.extract_text(soup.select_one(".cert-difficulty")),
            "prerequisites": self.parser.extract_text(soup.select_one(".cert-prerequisites")),
            "image_url": self.parser.extract_attribute(
                soup.select_one(".cert-image"), "src"
            ),
            "skills": [
                self.parser.extract_text(tag)
                for tag in soup.select(".skill-tag")
            ],
            "cert_url": self.parser.extract_attribute(
                soup.select_one("a.cert-link"), "href"
            ),
        }
        
        return {k: v for k, v in cert.items() if v}


class CertificationPathScraper:
    """Helper for scraping certifications by type."""
    
    def __init__(self):
        """Initialize certification scraper."""
        self.scraper = CertificationPathScraper()
    
    def scrape_by_issuer(self, issuer: str) -> List[Dict[str, Any]]:
        """
        Scrape certifications from a specific issuer.
        
        Args:
            issuer: Issuer name
            
        Returns:
            List of certifications from issuer
        """
        logger.info(f"Scraping certifications from issuer: {issuer}")
        
        try:
            certifications = self.scraper.scrape()
            return certifications
        except Exception as e:
            logger.error(f"Error scraping issuer certifications {issuer}: {e}")
            return []
