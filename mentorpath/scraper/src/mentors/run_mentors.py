"""
Mentor Collection Orchestrator

Runs all mentor scrapers and collects their data.
"""
import asyncio
import json
from typing import List, Dict, Any

from src.common.logger import get_logger
from src.mentors.iit_bombay_scraper import run as run_iitb_scraper
from src.mentors.iitgn_scraper import run as run_iitgn_scraper
from src.mentors.iit_bombay_scraper import run as run_iit_bombay_scraper
from src.mentors.iit_indore_cse_scraper import run as run_iit_indore_scraper
from src.mentors.iit_kanpur_scraper import run as run_iit_kanpur_scraper
from src.mentors.iit_jammu_faculty_scraper import run as run_iit_jammu_scraper
from src.mentors.iit_roorkee_scraper import run as run_iit_roorkee_scraper
from src.mentors.iit_ropar_scraper import run as run_iit_ropar_scraper
from src.mentors.iitbbs_faculty_scraper import run as run_iitbbs_scraper
from src.mentors.iitism_faculty_scraper import run as run_iitism_scraper
from src.mentors.iittp_cse_scraper import run as run_iittp_scraper

logger = get_logger(__name__)


class MentorCollector:
    """Collects mentor data from all available sources."""
    
    def __init__(self):
        """Initialize mentor collector."""
        self.scrapers = [
            {
                "name": "IIT Bombay",
                "scraper": run_iitb_scraper,
                "enabled": True
            },
            {
                "name": "IIT Gandhinagar",
                "scraper": run_iitgn_scraper,
                "enabled": True
            },
            {
                "name": "IIT Bombay All",
                "scraper": run_iit_bombay_scraper,
                "enabled": True
            },
            {
                "name": "IIT Indore CSE",
                "scraper": run_iit_indore_scraper,
                "enabled": True
            },
            {
                "name": "IIT Kanpur",
                "scraper": run_iit_kanpur_scraper,
                "enabled": True
            },
            {
                "name": "IIT Jammu",
                "scraper": run_iit_jammu_scraper,
                "enabled": True
            },
            {
                "name": "IIT Roorkee",
                "scraper": run_iit_roorkee_scraper,
                "enabled": True
            },
            {
                "name": "IIT Ropar",
                "scraper": run_iit_ropar_scraper,
                "enabled": True
            },
            {
                "name": "IIT Bhubaneswar",
                "scraper": run_iitbbs_scraper,
                "enabled": True
            },
            {
                "name": "IIT ISM Dhanbad",
                "scraper": run_iitism_scraper,
                "enabled": True
            },
            {
                "name": "IIT Tirupati CSE",
                "scraper": run_iittp_scraper,
                "enabled": True
            },
            # Add more institution scrapers here
            # {
            #     "name": "IIT Delhi",
            #     "scraper": run_iitd_scraper,
            #     "enabled": False
            # },
            # {
            #     "name": "BITS Pilani",
            #     "scraper": run_bits_scraper,
            #     "enabled": False
            # },
        ]
        self.all_records = []
        self.stats = {
            "total_records": 0,
            "successful_scrapers": 0,
            "failed_scrapers": 0,
            "scrapers_run": []
        }
    
    def collect_from_all_sources(self) -> List[Dict[str, Any]]:
        """
        Run all enabled mentor scrapers and collect data.
        
        Returns:
            List of all mentor records from all sources
        """
        logger.info("=" * 60)
        logger.info("Starting Mentor Collection from All Sources")
        logger.info("=" * 60)
        
        for scraper_config in self.scrapers:
            if not scraper_config["enabled"]:
                logger.info(f"[SKIP] Skipping {scraper_config['name']} (disabled)")
                continue
            
            try:
                logger.info(f"\n[RUN] Running {scraper_config['name']} scraper...")
                records = scraper_config["scraper"]()
                
                if records:
                    self.all_records.extend(records)
                    self.stats["total_records"] += len(records)
                    self.stats["successful_scrapers"] += 1
                    self.stats["scrapers_run"].append({
                        "name": scraper_config["name"],
                        "count": len(records),
                        "status": "success"
                    })
                    logger.info(f"[OK] {scraper_config['name']}: {len(records)} records collected")
                else:
                    logger.warning(f"[WARNING] {scraper_config['name']}: 0 records collected")
                    self.stats["scrapers_run"].append({
                        "name": scraper_config["name"],
                        "count": 0,
                        "status": "success"
                    })
            
            except Exception as e:
                logger.error(f"[ERROR] Error running {scraper_config['name']}: {e}")
                self.stats["failed_scrapers"] += 1
                self.stats["scrapers_run"].append({
                    "name": scraper_config["name"],
                    "count": 0,
                    "status": "failed",
                    "error": str(e)
                })
        
        logger.info("\n" + "=" * 60)
        logger.info(f"Collection Complete: {self.stats['total_records']} total records")
        logger.info("=" * 60)
        
        return self.all_records
    
    def get_raw_json(self) -> str:
        """
        Get all collected records as JSON.
        
        Returns:
            JSON string of all records
        """
        return json.dumps(self.all_records, indent=2)
    
    def get_stats(self) -> Dict[str, Any]:
        """
        Get collection statistics.
        
        Returns:
            Dictionary with statistics
        """
        return self.stats
    
    def enable_scraper(self, scraper_name: str) -> bool:
        """
        Enable a specific scraper by name.
        
        Args:
            scraper_name: Name of scraper to enable
            
        Returns:
            True if enabled, False if not found
        """
        for scraper in self.scrapers:
            if scraper["name"].lower() == scraper_name.lower():
                scraper["enabled"] = True
                logger.info(f"Enabled: {scraper['name']}")
                return True
        return False
    
    def disable_scraper(self, scraper_name: str) -> bool:
        """
        Disable a specific scraper by name.
        
        Args:
            scraper_name: Name of scraper to disable
            
        Returns:
            True if disabled, False if not found
        """
        for scraper in self.scrapers:
            if scraper["name"].lower() == scraper_name.lower():
                scraper["enabled"] = False
                logger.info(f"Disabled: {scraper['name']}")
                return True
        return False
    
    def list_scrapers(self) -> List[Dict[str, Any]]:
        """
        List all available scrapers and their status.
        
        Returns:
            List of scraper configurations
        """
        return [
            {
                "name": s["name"],
                "enabled": s["enabled"]
            }
            for s in self.scrapers
        ]


def run():
    """
    Main entry point for mentor collection.
    
    Returns:
        List of all mentor records
    """
    collector = MentorCollector()
    records = collector.collect_from_all_sources()
    return records


if __name__ == "__main__":
    records = run()
    print(json.dumps(records, indent=2))
