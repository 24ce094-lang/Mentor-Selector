"""
Mentor Data Pipeline

Validates, normalizes, and stores mentor data in MongoDB.
"""
import json
from typing import List, Dict, Any, Optional
from datetime import datetime

from src.common.logger import get_logger
from src.common.database import db
from src.pipelines.index_to_opensearch import index_to_opensearch

logger = get_logger(__name__)


class MentorPipeline:
    """Pipeline for processing mentor data."""
    
    def __init__(self):
        """Initialize the mentor pipeline."""
        self.stats = {
            "validated": 0,
            "normalized": 0,
            "inserted": 0,
            "updated": 0,
            "failed": 0,
            "errors": []
        }
    
    def validate_mentor(self, mentor: Dict[str, Any]) -> bool:
        """
        Validate mentor record.
        
        Args:
            mentor: Mentor record to validate
            
        Returns:
            True if valid, False otherwise
        """
        required_fields = ["name", "institution", "domain"]
        
        # Check required fields
        for field in required_fields:
            if not mentor.get(field):
                logger.warning(f"Missing required field '{field}' for mentor: {mentor.get('name', 'Unknown')}")
                self.stats["failed"] += 1
                self.stats["errors"].append(f"Missing {field}: {mentor.get('name', 'Unknown')}")
                return False
        
        # Validate data types
        if not isinstance(mentor.get("name"), str):
            logger.warning(f"Invalid name type for mentor")
            self.stats["failed"] += 1
            return False
        
        if not isinstance(mentor.get("expertise"), list):
            if isinstance(mentor.get("expertise"), str):
                mentor["expertise"] = [mentor["expertise"]]
        
        self.stats["validated"] += 1
        return True
    
    def normalize_mentor(self, mentor: Dict[str, Any]) -> Dict[str, Any]:
        """
        Normalize mentor data.
        
        Args:
            mentor: Raw mentor record
            
        Returns:
            Normalized mentor record
        """
        normalized = {
            "name": (mentor.get("name") or "").strip(),
            "institution": (mentor.get("institution") or "").strip(),
            "domain": (mentor.get("domain") or "").strip(),
            "email": (mentor.get("email") or "").strip(),
            "designation": (mentor.get("designation") or "").strip(),
            "experience": (mentor.get("experience") or "").strip(),
            "bio": (mentor.get("bio") or "").strip(),
            "profileUrl": (mentor.get("profileUrl") or mentor.get("profile_url") or "").strip(),
            "image": (mentor.get("image") or "").strip() or None,
            "expertise": [
                str(exp).strip() 
                for exp in mentor.get("expertise", []) 
                if exp and str(exp).strip()
            ],
            "source": (mentor.get("source") or "manual").strip(),
            "scrapedAt": mentor.get("scrapedAt") or datetime.now().isoformat(),
            "createdAt": datetime.now().isoformat(),
            "updatedAt": datetime.now().isoformat(),
            "isActive": True
        }
        
        self.stats["normalized"] += 1
        return normalized
    
    def check_duplicate(self, mentor: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Check if mentor already exists in database.
        
        Args:
            mentor: Mentor record
            
        Returns:
            Existing mentor record or None
        """
        try:
            # Use mentors collection
            coll = getattr(db, "mentors")

            # 1) Strongest key: email (if present)
            if mentor.get("email"):
                existing = coll.find_one({"email": mentor["email"]})
                if existing:
                    return existing

            # 2) Next best: profile URL (if present) - handles many IIT pages
            profile_url = (mentor.get("profileUrl") or mentor.get("profile_url") or "").strip()
            if profile_url:
                existing = coll.find_one({"profileUrl": profile_url})
                if existing:
                    return existing
                existing = coll.find_one({"profile_url": profile_url})
                if existing:
                    return existing

            # 3) Fallback: name + institution (prevents cross-IIT overwrites)
            return coll.find_one({
                "name": mentor["name"],
                "institution": mentor.get("institution", "")
            })
        except Exception as e:
            logger.error(f"Error checking duplicate: {e}")
            return None
    
    def insert_mentor(self, mentor: Dict[str, Any]) -> Optional[str]:
        """
        Insert or update mentor in database.
        
        Args:
            mentor: Normalized mentor record
            
        Returns:
            MongoDB inserted_id or updated_id, or None on failure
        """
        try:
            # Determine collection for this institution
            collection_name = 'mentors'  # Use single collection
            coll = getattr(db, collection_name)

            existing = self.check_duplicate(mentor)

            if existing:
                # Update existing record
                mentor["updatedAt"] = datetime.now().isoformat()
                result = coll.update_one(
                    {"_id": existing["_id"]},
                    {"$set": mentor}
                )
                
                if result.modified_count > 0:
                    self.stats["updated"] += 1
                    # Index to OpenSearch
                    index_to_opensearch(mentor, str(existing["_id"]))
                    return str(existing["_id"])
                else:
                    # No changes detected for existing mentor, still try index to OpenSearch to be safe
                    index_to_opensearch(mentor, str(existing["_id"]))
                    return str(existing["_id"])
            else:
                # Insert new record
                result = coll.insert_one(mentor)
                self.stats["inserted"] += 1
                # Index to OpenSearch
                index_to_opensearch(mentor, str(result.inserted_id))
                return str(result.inserted_id)
        
        except Exception as e:
            logger.error(f"Error inserting mentor {mentor.get('name')}: {e}")
            self.stats["failed"] += 1
            self.stats["errors"].append(f"Insert failed for {mentor.get('name')}: {str(e)}")
            return None
    
    def process_batch(self, mentors: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Process a batch of mentor records.
        
        Args:
            mentors: List of mentor records
            
        Returns:
            Processing statistics
        """
        logger.info(f"Processing {len(mentors)} mentor records")
        
        for mentor in mentors:
            # Validate
            if not self.validate_mentor(mentor):
                continue
            
            # Normalize
            normalized = self.normalize_mentor(mentor)
            
            # Insert/Update
            self.insert_mentor(normalized)
        
        return self.stats
    
    def get_stats(self) -> Dict[str, Any]:
        """
        Get processing statistics.
        
        Returns:
            Statistics dictionary
        """
        return self.stats
    
    def reset_stats(self):
        """Reset statistics."""
        self.stats = {
            "validated": 0,
            "normalized": 0,
            "inserted": 0,
            "updated": 0,
            "failed": 0,
            "errors": []
        }


def run_pipeline(mentors: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Run the mentor pipeline.
    
    Args:
        mentors: List of mentor records from scrapers
        
    Returns:
        Pipeline statistics
    """
    logger.info("=" * 60)
    logger.info("Starting Mentor Data Pipeline")
    logger.info("=" * 60)
    
    pipeline = MentorPipeline()
    stats = pipeline.process_batch(mentors)
    
    logger.info("\n" + "=" * 60)
    logger.info("Mentor Pipeline Complete")
    logger.info(f"Validated: {stats['validated']}")
    logger.info(f"Normalized: {stats['normalized']}")
    logger.info(f"Inserted: {stats['inserted']}")
    logger.info(f"Updated: {stats['updated']}")
    logger.info(f"Failed: {stats['failed']}")
    if stats["errors"]:
        logger.info(f"Errors: {len(stats['errors'])}")
    logger.info("=" * 60)
    
    return stats


if __name__ == "__main__":
    # Example usage
    sample_mentors = [
        {
            "name": "Dr. John Doe",
            "institution": "IIT Bombay",
            "domain": "AI/ML",
            "email": "johndoe@iitb.ac.in",
            "designation": "Assistant Professor",
            "expertise": ["machine learning", "deep learning"]
        }
    ]
    
    stats = run_pipeline(sample_mentors)
    print(json.dumps(stats, indent=2))
