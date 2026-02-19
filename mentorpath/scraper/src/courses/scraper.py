"""Course scraper module."""
from typing import List, Dict, Any
from bs4 import BeautifulSoup

from src.common.base_scraper import CourseScraper
from src.common.logger import get_logger
from src.config.settings import settings

logger = get_logger(__name__)


class CoursePathScraper(CourseScraper):
    """Specialized scraper for MentorPath courses."""
    
    def __init__(self):
        """Initialize with course base URL."""
        super().__init__()
        self.base_url = settings.courses_base_url
    
    def scrape(self) -> List[Dict[str, Any]]:
        """
        Scrape all courses from MentorPath.
        
        Returns:
            List of course dictionaries
        """
        logger.info(f"Scraping courses from {self.base_url}")
        courses = []
        
        try:
            response = self.http_client.get("")
            soup = BeautifulSoup(response.text, "html.parser")
            
            course_elements = soup.select(".course-item")
            
            for element in course_elements:
                try:
                    course = self.parse_item(str(element))
                    if course:
                        courses.append(course)
                        self.scraped_count += 1
                except Exception as e:
                    logger.error(f"Error parsing course: {e}")
                    self.error_count += 1
            
        except Exception as e:
            logger.error(f"Error scraping courses: {e}")
            self.error_count += 1
        
        logger.info(f"Scraped {len(courses)} courses")
        return courses
    
    def parse_item(self, html: str) -> Dict[str, Any]:
        """
        Parse individual course from HTML.
        
        Args:
            html: HTML string of course element
            
        Returns:
            Dictionary with course data
        """
        soup = BeautifulSoup(html, "html.parser")
        
        course = {
            "title": self.parser.extract_text(soup.select_one(".course-title")),
            "description": self.parser.extract_text(soup.select_one(".course-description")),
            "instructor": self.parser.extract_text(soup.select_one(".course-instructor")),
            "price": self.parser.extract_text(soup.select_one(".course-price")),
            "duration": self.parser.extract_text(soup.select_one(".course-duration")),
            "level": self.parser.extract_text(soup.select_one(".course-level")),
            "image_url": self.parser.extract_attribute(
                soup.select_one(".course-image"), "src"
            ),
            "rating": self.parser.extract_text(soup.select_one(".course-rating")),
            "students": self.parser.extract_text(soup.select_one(".course-students")),
            "topics": [
                self.parser.extract_text(tag)
                for tag in soup.select(".topic-tag")
            ],
            "course_url": self.parser.extract_attribute(
                soup.select_one("a.course-link"), "href"
            ),
        }
        
        return {k: v for k, v in course.items() if v}


class CourseCategoryScraper:
    """Helper for scraping courses by category."""
    
    def __init__(self):
        """Initialize category scraper."""
        self.scraper = CoursePathScraper()
    
    def scrape_by_category(self, category: str) -> List[Dict[str, Any]]:
        """
        Scrape courses in a specific category.
        
        Args:
            category: Category name
            
        Returns:
            List of courses in category
        """
        logger.info(f"Scraping courses in category: {category}")
        
        try:
            # Implement category filtering
            courses = self.scraper.scrape()
            return courses
        except Exception as e:
            logger.error(f"Error scraping category {category}: {e}")
            return []
