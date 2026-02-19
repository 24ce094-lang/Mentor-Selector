"""
Base scraper class with common functionality.

Provides shared logic for all scraper modules.
"""
from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from datetime import datetime

from src.common import HTTPClient, get_logger, Parser

logger = get_logger(__name__)


class BaseScraper(ABC):
    """Abstract base scraper class."""
    
    def __init__(self, base_url: str = ""):
        """
        Initialize base scraper.
        
        Args:
            base_url: Base URL for scraping
        """
        self.base_url = base_url
        self.http_client = HTTPClient(base_url=base_url)
        self.parser = Parser
        self.scraped_count = 0
        self.error_count = 0
    
    @abstractmethod
    def scrape(self) -> List[Dict[str, Any]]:
        """
        Main scraping method to be implemented by subclasses.
        
        Returns:
            List of scraped items
        """
        pass
    
    @abstractmethod
    def parse_item(self, html: str) -> Dict[str, Any]:
        """
        Parse individual item from HTML.
        
        Args:
            html: HTML content
            
        Returns:
            Parsed item data
        """
        pass
    
    def log_stats(self):
        """Log scraping statistics."""
        logger.info(
            f"Scraping stats - Successful: {self.scraped_count}, "
            f"Errors: {self.error_count}"
        )
    
    def close(self):
        """Clean up resources."""
        self.http_client.close()
        self.log_stats()
        logger.info(f"{self.__class__.__name__} closed")


class MentorScraper(BaseScraper):
    """Scraper for mentor data."""
    
    def __init__(self):
        """Initialize mentor scraper."""
        super().__init__()
    
    def scrape(self) -> List[Dict[str, Any]]:
        """Scrape mentor data."""
        logger.info("Starting mentor scraping")
        mentors = []
        # Implementation here
        return mentors
    
    def parse_item(self, html: str) -> Dict[str, Any]:
        """Parse individual mentor."""
        # Implementation here
        return {}


class CourseScraper(BaseScraper):
    """Scraper for course data."""
    
    def __init__(self):
        """Initialize course scraper."""
        super().__init__()
    
    def scrape(self) -> List[Dict[str, Any]]:
        """Scrape course data."""
        logger.info("Starting course scraping")
        courses = []
        # Implementation here
        return courses
    
    def parse_item(self, html: str) -> Dict[str, Any]:
        """Parse individual course."""
        # Implementation here
        return {}


class RoadmapScraper(BaseScraper):
    """Scraper for roadmap data."""
    
    def __init__(self):
        """Initialize roadmap scraper."""
        super().__init__()
    
    def scrape(self) -> List[Dict[str, Any]]:
        """Scrape roadmap data."""
        logger.info("Starting roadmap scraping")
        roadmaps = []
        # Implementation here
        return roadmaps
    
    def parse_item(self, html: str) -> Dict[str, Any]:
        """Parse individual roadmap."""
        # Implementation here
        return {}


class CertificationScraper(BaseScraper):
    """Scraper for certification data."""
    
    def __init__(self):
        """Initialize certification scraper."""
        super().__init__()
    
    def scrape(self) -> List[Dict[str, Any]]:
        """Scrape certification data."""
        logger.info("Starting certification scraping")
        certifications = []
        # Implementation here
        return certifications
    
    def parse_item(self, html: str) -> Dict[str, Any]:
        """Parse individual certification."""
        # Implementation here
        return {}


class CareerScraper(BaseScraper):
    """Scraper for career data."""
    
    def __init__(self):
        """Initialize career scraper."""
        super().__init__()
    
    def scrape(self) -> List[Dict[str, Any]]:
        """Scrape career data."""
        logger.info("Starting career scraping")
        careers = []
        # Implementation here
        return careers
    
    def parse_item(self, html: str) -> Dict[str, Any]:
        """Parse individual career."""
        # Implementation here
        return {}
