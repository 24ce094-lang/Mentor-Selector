"""Career scraper module."""
from typing import List, Dict, Any
from bs4 import BeautifulSoup

from src.common.base_scraper import CareerScraper
from src.common.logger import get_logger
from src.config.settings import settings

logger = get_logger(__name__)


class CareerPathScraper(CareerScraper):
    """Specialized scraper for MentorPath careers."""
    
    def __init__(self):
        """Initialize with career base URL."""
        super().__init__()
        self.base_url = settings.careers_base_url
    
    def scrape(self) -> List[Dict[str, Any]]:
        """
        Scrape all careers from MentorPath.
        
        Returns:
            List of career dictionaries
        """
        logger.info(f"Scraping careers from {self.base_url}")
        careers = []
        
        try:
            response = self.http_client.get("")
            soup = BeautifulSoup(response.text, "html.parser")
            
            career_elements = soup.select(".career-item")
            
            for element in career_elements:
                try:
                    career = self.parse_item(str(element))
                    if career:
                        careers.append(career)
                        self.scraped_count += 1
                except Exception as e:
                    logger.error(f"Error parsing career: {e}")
                    self.error_count += 1
            
        except Exception as e:
            logger.error(f"Error scraping careers: {e}")
            self.error_count += 1
        
        logger.info(f"Scraped {len(careers)} careers")
        return careers
    
    def parse_item(self, html: str) -> Dict[str, Any]:
        """
        Parse individual career from HTML.
        
        Args:
            html: HTML string of career element
            
        Returns:
            Dictionary with career data
        """
        soup = BeautifulSoup(html, "html.parser")
        
        career = {
            "title": self.parser.extract_text(soup.select_one(".career-title")),
            "description": self.parser.extract_text(soup.select_one(".career-description")),
            "salary_range": self.parser.extract_text(soup.select_one(".career-salary")),
            "growth_rate": self.parser.extract_text(soup.select_one(".career-growth")),
            "required_skills": [
                self.parser.extract_text(tag)
                for tag in soup.select(".required-skill")
            ],
            "recommended_skills": [
                self.parser.extract_text(tag)
                for tag in soup.select(".recommended-skill")
            ],
            "industry": self.parser.extract_text(soup.select_one(".career-industry")),
            "level": self.parser.extract_text(soup.select_one(".career-level")),
            "career_url": self.parser.extract_attribute(
                soup.select_one("a.career-link"), "href"
            ),
        }
        
        return {k: v for k, v in career.items() if v}


class CareerPathScraper:
    """Helper for scraping careers by industry."""
    
    def __init__(self):
        """Initialize career scraper."""
        self.scraper = CareerPathScraper()
    
    def scrape_by_industry(self, industry: str) -> List[Dict[str, Any]]:
        """
        Scrape careers in a specific industry.
        
        Args:
            industry: Industry name
            
        Returns:
            List of careers in industry
        """
        logger.info(f"Scraping careers in industry: {industry}")
        
        try:
            careers = self.scraper.scrape()
            return careers
        except Exception as e:
            logger.error(f"Error scraping industry careers {industry}: {e}")
            return []
