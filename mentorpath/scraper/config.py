import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Scraper configuration
SCRAPER_CONFIG = {
    'timeout': 30,
    'retry_attempts': 3,
    'delay_between_requests': 2,
    'user_agents': [
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    ]
}

# Database configuration
DATABASE_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'port': int(os.getenv('DB_PORT', 27017)),
    'database': os.getenv('DB_NAME', 'mentorpath_scraper'),
}

# Search engine configuration
SEARCH_ENGINE = {
    'host': os.getenv('SEARCH_ENGINE_HOST', 'localhost'),
    'port': int(os.getenv('SEARCH_ENGINE_PORT', 9200)),
    'index': 'mentorpath'
}

# Logging configuration
LOGGING = {
    'level': os.getenv('LOG_LEVEL', 'INFO'),
    'file': 'logs/scraper.log'
}

# Sources configuration
SOURCES = {
    'courses': {
        'udemy': 'https://www.udemy.com',
        'coursera': 'https://www.coursera.org',
        'edx': 'https://www.edx.org'
    },
    'certifications': {
        'aws': 'https://aws.amazon.com/certification',
        'google_cloud': 'https://cloud.google.com/certification',
        'azure': 'https://learn.microsoft.com/en-us/certifications'
    }
}

# Feature flags
FEATURES = {
    'cache_enabled': True,
    'rate_limiting_enabled': True,
    'proxy_enabled': False
}
