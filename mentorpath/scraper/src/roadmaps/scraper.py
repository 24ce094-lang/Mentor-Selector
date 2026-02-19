"""Roadmap scraper module."""
from typing import List, Dict, Any
from bs4 import BeautifulSoup

from src.common.base_scraper import RoadmapScraper
from src.common.logger import get_logger
from src.config.settings import settings

logger = get_logger(__name__)


class RoadmapPathScraper(RoadmapScraper):
    """Specialized scraper for MentorPath roadmaps."""
    
    def __init__(self):
        """Initialize with roadmap base URL."""
        super().__init__()
        self.base_url = settings.roadmaps_base_url
    
    def scrape(self) -> List[Dict[str, Any]]:
        """
        Scrape all roadmaps from MentorPath.
        
        Returns:
            List of roadmap dictionaries
        """
        logger.info(f"Scraping roadmaps from {self.base_url}")
        roadmaps = []
        
        try:
            response = self.http_client.get("")
            soup = BeautifulSoup(response.text, "html.parser")
            
            roadmap_elements = soup.select(".roadmap-item")
            
            for element in roadmap_elements:
                try:
                    roadmap = self.parse_item(str(element))
                    if roadmap:
                        roadmaps.append(roadmap)
                        self.scraped_count += 1
                except Exception as e:
                    logger.error(f"Error parsing roadmap: {e}")
                    self.error_count += 1
            
        except Exception as e:
            logger.error(f"Error scraping roadmaps: {e}")
            self.error_count += 1
        
        logger.info(f"Scraped {len(roadmaps)} roadmaps")
        return roadmaps
    
    def parse_item(self, html: str) -> Dict[str, Any]:
        """
        Parse individual roadmap from HTML.
        
        Args:
            html: HTML string of roadmap element
            
        Returns:
            Dictionary with roadmap data
        """
        soup = BeautifulSoup(html, "html.parser")
        
        roadmap = {
            "title": self.parser.extract_text(soup.select_one(".roadmap-title")),
            "description": self.parser.extract_text(soup.select_one(".roadmap-description")),
            "difficulty": self.parser.extract_text(soup.select_one(".roadmap-difficulty")),
            "duration": self.parser.extract_text(soup.select_one(".roadmap-duration")),
            "milestones": [
                self.parser.extract_text(tag)
                for tag in soup.select(".milestone")
            ],
            "skills": [
                self.parser.extract_text(tag)
                for tag in soup.select(".skill-tag")
            ],
            "image_url": self.parser.extract_attribute(
                soup.select_one(".roadmap-image"), "src"
            ),
            "roadmap_url": self.parser.extract_attribute(
                soup.select_one("a.roadmap-link"), "href"
            ),
        }
        
        return {k: v for k, v in roadmap.items() if v}


class RoadmapPathScraper:
    """Helper for scraping learning roadmaps."""
    
    def __init__(self):
        """Initialize roadmap scraper."""
        self.scraper = RoadmapPathScraper()
    
    def scrape_by_skill(self, skill: str) -> List[Dict[str, Any]]:
        """
        Scrape roadmaps for a specific skill.
        
        Args:
            skill: Skill name
            
        Returns:
            List of roadmaps for skill
        """
        logger.info(f"Scraping roadmaps for skill: {skill}")
        
        try:
            roadmaps = self.scraper.scrape()
            return roadmaps
        except Exception as e:
            logger.error(f"Error scraping skill roadmaps {skill}: {e}")
            return []
