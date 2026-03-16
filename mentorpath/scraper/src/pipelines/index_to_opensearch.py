"""
OpenSearch Indexing Pipeline

Indexes mentor data into OpenSearch after successfully saving into MongoDB.
Does not break the pipeline if OpenSearch fails, just logs the error.
"""
import os
from typing import Dict, Any, Optional
import json

try:
    from opensearchpy import OpenSearch, helpers
    import urllib3
    # Disable SSL warnings for local dev
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
    HAS_OPENSEARCH = True
except ImportError:
    HAS_OPENSEARCH = False

from src.common.logger import get_logger    

logger = get_logger(__name__)

# Configurable host and index name
OPENSEARCH_HOST = os.environ.get("OPENSEARCH_HOST", "localhost")
OPENSEARCH_PORT = int(os.environ.get("OPENSEARCH_PORT", "9200"))
OPENSEARCH_INDEX = os.environ.get("OPENSEARCH_INDEX", "mentors")

class OpenSearchIndexer:
    """Handles indexing mentor documents into OpenSearch."""
    
    def __init__(self):
        """Initialize OpenSearch client."""
        self.client = None
        self.enabled = HAS_OPENSEARCH
        
        if self.enabled:
            try:
                # Initialize OpenSearch client (no authentication for local dev)
                self.client = OpenSearch(
                    hosts=[{'host': OPENSEARCH_HOST, 'port': OPENSEARCH_PORT}],
                    http_compress=True, # enables gzip compression for request bodies
                    use_ssl=False,
                    verify_certs=False,
                    ssl_assert_hostname=False,
                    ssl_show_warn=False
                )
                
                # Check connection
                if not self.client.ping():
                    logger.warning(f"Could not connect to OpenSearch at {OPENSEARCH_HOST}:{OPENSEARCH_PORT}")
                    self.enabled = False
                else:
                    logger.info(f"Successfully connected to OpenSearch at {OPENSEARCH_HOST}:{OPENSEARCH_PORT}")
                    
            except Exception as e:
                logger.error(f"Failed to initialize OpenSearch client: {e}")
                self.enabled = False
        else:
            logger.warning("opensearch-py package not installed. OpenSearch indexing is disabled.")

    def index_mentor(self, mentor: Dict[str, Any], mentor_id: str) -> bool:
        """
        Index a single mentor document into OpenSearch.
        
        Args:
            mentor: Normalized mentor record
            mentor_id: The MongoDB _id as string
            
        Returns:
            True if successful, False if failed or disabled
        """
        if not self.enabled or not self.client:
            return False
            
        try:
            # We ONLY index searchable fields, not the full document
            # The MongoDB _id is stored as mentor_id here
            search_doc = {
                "mentor_id": str(mentor_id),
                "name": mentor.get("name", ""),
                "institution": mentor.get("institution", ""),
                "domain": mentor.get("domain", ""),
                "designation": mentor.get("designation", ""),
                "expertise": mentor.get("expertise", []),
                "bio": mentor.get("bio", ""),
                "image": mentor.get("image", ""),
                "profileUrl": mentor.get("profileUrl", ""),
                "isActive": mentor.get("isActive", True),
                "createdAt": mentor.get("createdAt", "")
            }
            
            # Using the mentor_id as the OpenSearch document ID as well for easy updating
            response = self.client.index(
                index=OPENSEARCH_INDEX,
                body=search_doc,
                id=str(mentor_id),
                refresh=True
            )
            
            logger.debug(f"Successfully indexed mentor {mentor.get('name')} in OpenSearch. ID: {mentor_id}")
            return True
            
        except Exception as e:
            # OpenSearch failure must NOT break MongoDB insertion, so we catch all errors
            logger.error(f"Failed to index mentor {mentor.get('name')} to OpenSearch: {e}")
            return False

# Global instance
indexer = OpenSearchIndexer()

def index_to_opensearch(mentor: Dict[str, Any], mentor_id: str) -> bool:
    """Helper function to cleanly call the indexer."""
    return indexer.index_mentor(mentor, mentor_id)
