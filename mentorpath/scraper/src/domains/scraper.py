"""domain scraper module."""
from typing import List, Dict, Any
from bs4 import BeautifulSoup

from src.common.base_scraper import BaseScraper

from src.common.logger import get_logger
from src.config.settings import settings

logger = get_logger(__name__)


class domainPathScraper(BaseScraper):

    """Specialized scraper for MentorPath domains."""
    
    def __init__(self):
        """Initialize with domain base URL."""
        super().__init__()
        self.base_url = settings.domains_base_url
    
    def scrape(self) -> List[Dict[str, Any]]:
        """
        Scrape all domains from MentorPath.
        
        Returns:
            List of domain dictionaries
        """
        logger.info(f"Scraping domains from {self.base_url}")
        domains = []
        
        try:
            response = self.http_client.get("")
            soup = BeautifulSoup(response.text, "html.parser")
            
            domain_elements = soup.select(".domain-item")
            
            for element in domain_elements:
                try:
                    domain = self.parse_item(str(element))
                    if domain:
                        domains.append(domain)
                        self.scraped_count += 1
                except Exception as e:
                    logger.error(f"Error parsing domain: {e}")
                    self.error_count += 1
            
        except Exception as e:
            logger.error(f"Error scraping domains: {e}")
            self.error_count += 1
        
        logger.info(f"Scraped {len(domains)} domains")
        return domains
    
    def parse_item(self, html: str) -> Dict[str, Any]:
        """
        Parse individual domain from HTML.
        
        Args:
            html: HTML string of domain element
            
        Returns:
            Dictionary with domain data
        """
        soup = BeautifulSoup(html, "html.parser")
        
        domain = {
            "title": self.parser.extract_text(soup.select_one(".domain-title")),
            "description": self.parser.extract_text(soup.select_one(".domain-description")),
            "salary_range": self.parser.extract_text(soup.select_one(".domain-salary")),
            "growth_rate": self.parser.extract_text(soup.select_one(".domain-growth")),
            "required_skills": [
                self.parser.extract_text(tag)
                for tag in soup.select(".required-skill")
            ],
            "recommended_skills": [
                self.parser.extract_text(tag)
                for tag in soup.select(".recommended-skill")
            ],
            "industry": self.parser.extract_text(soup.select_one(".domain-industry")),
            "level": self.parser.extract_text(soup.select_one(".domain-level")),
            "domain_url": self.parser.extract_attribute(
                soup.select_one("a.domain-link"), "href"
            ),
        }
        
        return {k: v for k, v in domain.items() if v}


class DomainIndustryHelper:

    """Helper for scraping domains by industry."""
    
    def __init__(self):
        """Initialize domain scraper."""
        self.scraper = domainPathScraper()

    
    def scrape_by_industry(self, industry: str) -> List[Dict[str, Any]]:
        """
        Scrape domains in a specific industry.
        
        Args:
            industry: Industry name
            
        Returns:
            List of domains in industry
        """
        logger.info(f"Scraping domains in industry: {industry}")
        
        try:
            domains = self.scraper.scrape()
            return domains
        except Exception as e:
            logger.error(f"Error scraping industry domains {industry}: {e}")
            return []
