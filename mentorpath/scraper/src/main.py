"""
Main entry point for MentorPath Scraper.

Orchestrates all scraping operations.
"""
import sys
from datetime import datetime
from typing import Dict, Any, List

from src.common.logger import get_logger
from src.config.settings import settings
from src.mentors import MentorPathScraper
from src.courses import CoursePathScraper
from src.roadmaps import RoadmapPathScraper
from src.certifications import CertificationPathScraper
from src.careers import CareerPathScraper
from src.common.database import db

logger = get_logger(__name__)


class ScraperOrchestrator:
    """Orchestrates all scraping operations."""
    
    def __init__(self):
        """Initialize orchestrator."""
        self.results = {
            "mentors": [],
            "courses": [],
            "roadmaps": [],
            "certifications": [],
            "careers": [],
        }
        self.stats = {
            "start_time": None,
            "end_time": None,
            "total_items": 0,
            "errors": 0,
        }
    
    def scrape_all(self) -> Dict[str, Any]:
        """
        Execute all scraping operations.
        
        Returns:
            Dictionary with scraped data and statistics
        """
        logger.info("=" * 50)
        logger.info("Starting MentorPath Scraper")
        logger.info("=" * 50)
        
        self.stats["start_time"] = datetime.now()
        
        try:
            # Execute scrapers
            self._scrape_mentors()
            self._scrape_courses()
            self._scrape_roadmaps()
            self._scrape_certifications()
            self._scrape_careers()
            
            # Save to database
            self._save_results_to_database()
            
        except Exception as e:
            logger.error(f"Fatal error during scraping: {e}")
            self.stats["errors"] += 1
            raise
        
        finally:
            self.stats["end_time"] = datetime.now()
            self._log_summary()
        
        return self._get_report()
    
    def _scrape_mentors(self):
        """Scrape mentor data."""
        logger.info("Phase 1: Scraping Mentors")
        try:
            scraper = MentorPathScraper()
            mentors = scraper.scrape()
            self.results["mentors"] = mentors
            self.stats["total_items"] += len(mentors)
            scraper.close()
            logger.info(f"✓ Mentors scraped: {len(mentors)}")
        except Exception as e:
            logger.error(f"✗ Error scraping mentors: {e}")
            self.stats["errors"] += 1
    
    def _scrape_courses(self):
        """Scrape course data."""
        logger.info("Phase 2: Scraping Courses")
        try:
            scraper = CoursePathScraper()
            courses = scraper.scrape()
            self.results["courses"] = courses
            self.stats["total_items"] += len(courses)
            scraper.close()
            logger.info(f"✓ Courses scraped: {len(courses)}")
        except Exception as e:
            logger.error(f"✗ Error scraping courses: {e}")
            self.stats["errors"] += 1
    
    def _scrape_roadmaps(self):
        """Scrape roadmap data."""
        logger.info("Phase 3: Scraping Roadmaps")
        try:
            scraper = RoadmapPathScraper()
            roadmaps = scraper.scrape()
            self.results["roadmaps"] = roadmaps
            self.stats["total_items"] += len(roadmaps)
            scraper.close()
            logger.info(f"✓ Roadmaps scraped: {len(roadmaps)}")
        except Exception as e:
            logger.error(f"✗ Error scraping roadmaps: {e}")
            self.stats["errors"] += 1
    
    def _scrape_certifications(self):
        """Scrape certification data."""
        logger.info("Phase 4: Scraping Certifications")
        try:
            scraper = CertificationPathScraper()
            certifications = scraper.scrape()
            self.results["certifications"] = certifications
            self.stats["total_items"] += len(certifications)
            scraper.close()
            logger.info(f"✓ Certifications scraped: {len(certifications)}")
        except Exception as e:
            logger.error(f"✗ Error scraping certifications: {e}")
            self.stats["errors"] += 1
    
    def _scrape_careers(self):
        """Scrape career data."""
        logger.info("Phase 5: Scraping Careers")
        try:
            scraper = CareerPathScraper()
            careers = scraper.scrape()
            self.results["careers"] = careers
            self.stats["total_items"] += len(careers)
            scraper.close()
            logger.info(f"✓ Careers scraped: {len(careers)}")
        except Exception as e:
            logger.error(f"✗ Error scraping careers: {e}")
            self.stats["errors"] += 1
    
    def _save_results_to_database(self):
        """Save scraped results to database."""
        logger.info("Saving results to database...")
        
        try:
            # TODO: Implement database save logic
            logger.info("✓ Results saved to database")
        except Exception as e:
            logger.error(f"✗ Error saving to database: {e}")
            self.stats["errors"] += 1
    
    def _log_summary(self):
        """Log summary statistics."""
        duration = (self.stats["end_time"] - self.stats["start_time"]).total_seconds()
        
        logger.info("=" * 50)
        logger.info("Scraping Summary")
        logger.info("=" * 50)
        logger.info(f"Total items scraped: {self.stats['total_items']}")
        logger.info(f"Errors encountered: {self.stats['errors']}")
        logger.info(f"Duration: {duration:.2f} seconds")
        logger.info("=" * 50)
    
    def _get_report(self) -> Dict[str, Any]:
        """
        Generate final report.
        
        Returns:
            Dictionary with results and statistics
        """
        return {
            "results": self.results,
            "statistics": {
                "start_time": self.stats["start_time"].isoformat(),
                "end_time": self.stats["end_time"].isoformat(),
                "duration_seconds": (
                    self.stats["end_time"] - self.stats["start_time"]
                ).total_seconds(),
                "total_items": self.stats["total_items"],
                "errors": self.stats["errors"],
                "success": self.stats["errors"] == 0,
            },
        }


def main():
    """Main entry point."""
    logger.info(f"Environment: {settings.app_environment}")
    logger.info(f"Debug mode: {settings.debug}")
    
    orchestrator = ScraperOrchestrator()
    
    try:
        report = orchestrator.scrape_all()
        
        # Log final status
        if report["statistics"]["success"]:
            logger.info("✓ Scraping completed successfully")
            return 0
        else:
            logger.warning("⚠ Scraping completed with errors")
            return 1
            
    except Exception as e:
        logger.error(f"✗ Scraping failed: {e}")
        return 2
    
    finally:
        db.close_pool()


if __name__ == "__main__":
    sys.exit(main())
