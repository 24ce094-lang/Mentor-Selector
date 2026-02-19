#!/usr/bin/env python3
"""
Unified Scraper Entry Point

Run all available scrapers with a single command.
"""
import sys
import argparse
import json
from datetime import datetime
from typing import Dict, Any, List

from src.common.logger import get_logger
from src.mentors.run_mentors import MentorCollector
from src.pipelines.mentor_pipeline import run_pipeline as run_mentor_pipeline

logger = get_logger(__name__)


class UnifiedScraper:
    """Main orchestrator for all scrapers."""
    
    def __init__(self):
        """Initialize unified scraper."""
        self.results = {
            "mentors": {
                "raw": [],
                "stats": {}
            }
        }
        self.start_time = None
        self.end_time = None
    
    def run_all_scrapers(self, run_pipeline: bool = True) -> Dict[str, Any]:
        """
        Run all available scrapers.
        
        Args:
            run_pipeline: Whether to run data pipelines
            
        Returns:
            Combined results from all scrapers
        """
        self.start_time = datetime.now()
        
        logger.info("")
        logger.info("[START] " + "=" * 50)
        logger.info("UNIFIED MENTORPATH SCRAPER")
        logger.info("Started at: " + self.start_time.strftime('%Y-%m-%d %H:%M:%S'))
        logger.info("[START] " + "=" * 50)
        
        # Run mentors scraper
        self._scrape_mentors(run_pipeline)
        
        # More scrapers can be added here
        # self._scrape_courses()
        # self._scrape_certifications()
        # self._scrape_roadmaps()
        # self._scrape_careers()
        
        self.end_time = datetime.now()
        duration = (self.end_time - self.start_time).total_seconds()
        
        logger.info("")
        logger.info("[COMPLETE] " + "=" * 45)
        logger.info("SCRAPING COMPLETE")
        logger.info(f"Duration: {duration:.2f} seconds")
        logger.info("[COMPLETE] " + "=" * 45)
        logger.info("\n")
        
        return self._get_final_report()
    
    def _scrape_mentors(self, run_pipeline: bool = True):
        """
        Run mentor scraper and pipeline.
        
        Args:
            run_pipeline: Whether to run the pipeline
        """
        logger.info("\n[SECTION] ========== MENTORS MODULE ==========")
        
        # Step 1: Collect from all sources
        collector = MentorCollector()
        raw_mentors = collector.collect_from_all_sources()
        
        self.results["mentors"]["raw"] = raw_mentors
        self.results["mentors"]["collection_stats"] = collector.get_stats()
        
        if not raw_mentors:
            logger.warning("[WARNING] No mentor records collected")
            logger.info("════════════════════════════════════════════════\n")
            return
        
        logger.info(f"\n[OK] Collected {len(raw_mentors)} mentor records")
        
        # Step 2: Run pipeline if enabled
        if run_pipeline:
            logger.info("\nRunning mentor data pipeline...")
            pipeline_stats = run_mentor_pipeline(raw_mentors)
            self.results["mentors"]["pipeline_stats"] = pipeline_stats
        else:
            logger.info("[INFO] Pipeline disabled")
        
        logger.info("=" * 50 + "\n")
    
    def run_scraper_by_name(self, scraper_name: str, run_pipeline: bool = True):
        """
        Run a specific scraper by name.
        
        Args:
            scraper_name: Name of scraper to run
            run_pipeline: Whether to run pipeline
        """
        scraper_name = scraper_name.lower()
        
        if scraper_name == "mentors":
            self.start_time = datetime.now()
            self._scrape_mentors(run_pipeline)
            self.end_time = datetime.now()
        else:
            logger.error(f"Unknown scraper: {scraper_name}")
            logger.info("Available scrapers: mentors")
            sys.exit(1)
    
    def list_available_scrapers(self) -> List[str]:
        """
        List all available scrapers.
        
        Returns:
            List of scraper names
        """
        return ["mentors"]  # Add more as implemented
    
    def _get_final_report(self) -> Dict[str, Any]:
        """
        Generate final report.
        
        Returns:
            Final statistics and results
        """
        report = {
            "startTime": self.start_time.isoformat() if self.start_time else None,
            "endTime": self.end_time.isoformat() if self.end_time else None,
            "duration": (self.end_time - self.start_time).total_seconds() if self.start_time and self.end_time else 0,
            "scrapers": {}
        }
        
        if "mentors" in self.results and self.results["mentors"]["raw"]:
            report["scrapers"]["mentors"] = {
                "totalRecords": len(self.results["mentors"]["raw"]),
                "collectionStats": self.results["mentors"].get("collection_stats", {}),
                "pipelineStats": self.results["mentors"].get("pipeline_stats", {})
            }
        
        return report


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="MentorPath Unified Scraper - Run all scrapers with one command",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Run all scrapers with pipeline
  python run_all_scrapers.py
  
  # Run specific scraper
  python run_all_scrapers.py --scraper mentors
  
  # Run without pipeline
  python run_all_scrapers.py --no-pipeline
  
  # List available scrapers
  python run_all_scrapers.py --list
  
  # Save results to JSON file
  python run_all_scrapers.py --output results.json
        """
    )
    
    parser.add_argument(
        "--scraper",
        type=str,
        help="Run specific scraper (e.g., 'mentors')"
    )
    
    parser.add_argument(
        "--no-pipeline",
        action="store_true",
        help="Skip data pipeline (collect data only)"
    )
    
    parser.add_argument(
        "--list",
        action="store_true",
        help="List available scrapers"
    )
    
    parser.add_argument(
        "--output",
        type=str,
        help="Save results to JSON file"
    )
    
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose logging"
    )
    
    args = parser.parse_args()
    
    scraper = UnifiedScraper()
    
    # Handle --list
    if args.list:
        available = scraper.list_available_scrapers()
        logger.info("Available scrapers:")
        for s in available:
            logger.info(f"  - {s}")
        return
    
    # Run scraper
    run_pipeline = not args.no_pipeline
    
    try:
        if args.scraper:
            scraper.run_scraper_by_name(args.scraper, run_pipeline)
        else:
            scraper.run_all_scrapers(run_pipeline)
        
        # Save results if requested
        if args.output:
            report = scraper._get_final_report()
            with open(args.output, "w") as f:
                json.dump(report, f, indent=2)
            logger.info(f"Results saved to: {args.output}")
    
    except KeyboardInterrupt:
        logger.info("\n⊗ Scraping interrupted by user")
        sys.exit(130)
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
