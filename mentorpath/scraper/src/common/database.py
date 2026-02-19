"""
Database connection and session management.

Handles MongoDB connections.
"""
from typing import Optional, Dict, List, Any
import os
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError

from src.config.settings import settings
from src.common.logger import get_logger

logger = get_logger(__name__)


class MongoDBManager:
    """Manages MongoDB connections."""
    
    _instance = None
    _client = None
    _db = None
    
    def __new__(cls):
        """Singleton pattern to ensure only one instance exists."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        """Initialize MongoDB connection."""
        if self._initialized:
            return
        
        self._connect()
        self._initialized = True
    
    def _connect(self):
        """Initialize MongoDB connection."""
        try:
            # Get MongoDB URI from environment or use default
            mongodb_uri = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
            mongodb_db = os.getenv("MONGODB_DATABASE", "mentorpath")
            
            logger.info(f"Connecting to MongoDB: {mongodb_uri}")
            
            self._client = MongoClient(
                mongodb_uri,
                serverSelectionTimeoutMS=5000,
                connectTimeoutMS=10000
            )
            
            # Test connection
            self._client.admin.command('ping')
            
            self._db = self._client[mongodb_db]
            
            logger.info(f"[OK] MongoDB connected successfully: {mongodb_db}")
        
        except (ConnectionFailure, ServerSelectionTimeoutError) as e:
            logger.warning(f"MongoDB connection warning: {e}")
            logger.info("Continuing without MongoDB - data will not persist")
            # Don't raise - allow app to continue without MongoDB
        except Exception as e:
            logger.error(f"MongoDB connection error: {e}")
            raise
    
    def get_database(self):
        """
        Get MongoDB database instance.
        
        Returns:
            MongoDB database object
        """
        if self._db is None:
            self._connect()
        return self._db
    
    def get_client(self):
        """
        Get MongoDB client.
        
        Returns:
            MongoDB client
        """
        return self._client
    
    def is_connected(self) -> bool:
        """
        Check if connected to MongoDB.
        
        Returns:
            True if connected, False otherwise
        """
        try:
            if self._client:
                self._client.admin.command('ping')
                return True
        except Exception:
            pass
        return False
    
    def close(self):
        """Close MongoDB connection."""
        if self._client:
            self._client.close()
            logger.info("MongoDB connection closed")


class MongoDatabaseProxy:
    """Proxy class to allow db.collection_name.operation() syntax."""
    
    def __init__(self, db_instance: MongoDBManager):
        """Initialize database proxy.
        
        Args:
            db_instance: MongoDBManager instance
        """
        self._db_instance = db_instance
    
    def __getattr__(self, collection_name: str):
        """
        Get a collection from MongoDB.
        
        Args:
            collection_name: Name of the collection
            
        Returns:
            MongoDB collection object
        """
        db = self._db_instance.get_database()
        if db is None:
            logger.warning(f"MongoDB not connected - operations on {collection_name} will fail")
            return None
        return db[collection_name]


# Create singleton manager instance
_mongo_manager = MongoDBManager()

# Create proxy instance for convenient db.collection_name.operation() syntax
db = MongoDatabaseProxy(_mongo_manager)

