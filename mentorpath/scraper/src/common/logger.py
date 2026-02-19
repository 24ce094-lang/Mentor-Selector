"""
Logging configuration and utilities.

Provides centralized logging setup with rotating file handlers and console output.
"""
import logging
import logging.handlers
import os
from typing import Optional
from pathlib import Path
import colorlog

from src.config.settings import settings


class LoggerSetup:
    """Manages logger configuration and initialization."""
    
    _initialized_loggers = {}
    
    @classmethod
    def setup_logger(
        cls,
        name: str,
        level: Optional[str] = None,
        log_file: Optional[str] = None,
    ) -> logging.Logger:
        """
        Set up and return a logger with console and file handlers.
        
        Args:
            name: Logger name (typically __name__)
            level: Log level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
            log_file: Optional log file path
            
        Returns:
            Configured logger instance
        """
        # Return cached logger if already configured
        if name in cls._initialized_loggers:
            return cls._initialized_loggers[name]
        
        # Create logger
        logger = logging.getLogger(name)
        level = level or settings.logging.level
        logger.setLevel(getattr(logging, level.upper()))
        
        # Prevent duplicate handlers
        if logger.handlers:
            return logger
        
        # Create formatters
        detailed_formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        
        # Console handler with colors
        console_handler = colorlog.StreamHandler()
        console_handler.setLevel(getattr(logging, level.upper()))
        console_formatter = colorlog.ColoredFormatter(
            "%(log_color)s%(asctime)s - %(name)s - %(levelname)s%(reset)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
            log_colors={
                "DEBUG": "cyan",
                "INFO": "green",
                "WARNING": "yellow",
                "ERROR": "red",
                "CRITICAL": "red,bg_white",
            },
        )
        console_handler.setFormatter(console_formatter)
        logger.addHandler(console_handler)
        
        # File handler with rotation
        if log_file is None:
            log_dir = Path(settings.logging.log_dir)
            log_dir.mkdir(parents=True, exist_ok=True)
            log_file = log_dir / f"{name}.log"
        
        file_handler = logging.handlers.RotatingFileHandler(
            log_file,
            maxBytes=settings.logging.max_log_size,
            backupCount=settings.logging.backup_count,
        )
        file_handler.setLevel(logging.DEBUG)  # Always log debug to file
        file_handler.setFormatter(detailed_formatter)
        logger.addHandler(file_handler)
        
        # Cache the logger
        cls._initialized_loggers[name] = logger
        
        return logger
    
    @classmethod
    def get_logger(cls, name: str) -> logging.Logger:
        """Get or create a logger by name."""
        if name not in cls._initialized_loggers:
            return cls.setup_logger(name)
        return cls._initialized_loggers[name]


def get_logger(name: str) -> logging.Logger:
    """
    Convenience function to get a logger.
    
    Args:
        name: Logger name (use __name__)
        
    Returns:
        Configured logger instance
    """
    return LoggerSetup.get_logger(name)
