"""
Configuration management for MentorPath Scraper.

Handles environment-based settings, database connections, and scraping configurations.
"""
import os
from typing import List, Optional
from dotenv import load_dotenv
from pydantic_settings import BaseSettings
from pydantic import ConfigDict

# Load environment variables from .env file
load_dotenv()


class DatabaseSettings(BaseSettings):
    """Database connection configuration."""
    
    host: str = "localhost"
    port: int = 5432
    user: str = "postgres"
    password: str = "postgres"
    database: str = "mentorpath"
    pool_size: int = 10
    max_overflow: int = 20
    pool_timeout: int = 30
    
    class Config:
        env_prefix = "DB_"
        case_sensitive = False


class ScraperSettings(BaseSettings):
    """Web scraper configuration."""
    
    # Request settings
    request_timeout: int = 30
    max_retries: int = 3
    retry_backoff_factor: float = 2.0
    connection_pool_size: int = 10
    
    # Scraping behavior
    headless_browser: bool = True
    javascript_wait_time: int = 10
    browser_user_agent: str = (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
    
    # Rate limiting
    rate_limit_delay: float = 1.0
    concurrent_requests: int = 5
    
    # Proxy settings
    use_proxy: bool = False
    proxy_list: List[str] = []
    
    # Retry configuration
    exponential_base: float = 2.0
    max_wait_time: int = 300
    
    class Config:
        env_prefix = "SCRAPER_"
        case_sensitive = False


class LoggingSettings(BaseSettings):
    """Logging configuration."""
    
    level: str = "INFO"
    log_dir: str = "./logs"
    max_log_size: int = 10 * 1024 * 1024  # 10MB
    backup_count: int = 5
    format: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    class Config:
        env_prefix = "LOG_"
        case_sensitive = False


class Settings(BaseSettings):
    """Main application settings."""
    
    # Application
    app_name: str = "MentorPath Scraper"
    app_environment: str = "development"
    debug: bool = True
    
    # Sub-settings
    database: DatabaseSettings = DatabaseSettings()
    scraper: ScraperSettings = ScraperSettings()
    logging: LoggingSettings = LoggingSettings()
    
    # API endpoints (can be overridden by environment)
    mentors_base_url: str = "https://www.mentorpath.com/mentors"
    courses_base_url: str = "https://www.mentorpath.com/courses"
    roadmaps_base_url: str = "https://www.mentorpath.com/roadmaps"
    certifications_base_url: str = "https://www.mentorpath.com/certifications"
    careers_base_url: str = "https://www.mentorpath.com/careers"
    
    model_config = ConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        nested_delimiter="__",
        extra="ignore"  # Ignore extra environment variables
    )
    
    @property
    def is_production(self) -> bool:
        """Check if running in production environment."""
        return self.app_environment.lower() == "production"
    
    @property
    def database_url(self) -> str:
        """Build database connection URL."""
        return (
            f"postgresql://{self.database.user}:{self.database.password}@"
            f"{self.database.host}:{self.database.port}/{self.database.database}"
        )


# Global settings instance
settings = Settings()
