"""
MentorPath Scraper - Architecture Documentation
================================================

Complete Production-Grade Web Scraper Framework
"""

# Project Overview
# ================

The MentorPath Scraper is a professional-grade web scraping framework designed to collect
and manage data from the MentorPath platform with focus on:

✓ Modularity      - Each data type (mentors, courses, etc.) has dedicated scraper
✓ Reliability     - Automatic retry with exponential backoff, error handling
✓ Performance     - Connection pooling, rate limiting, concurrent requests
✓ Maintainability - Clean code, comprehensive logging, well-documented
✓ Production Ready - Environment-based configuration, statistics, error tracking

---

# Directory Structure
# ===================

mentorpath/scraper/
│
├── src/                          # Main source code
│   ├── __init__.py
│   ├── main.py                   # Main orchestrator (entry point)
│   │
│   ├── config/
│   │   ├── __init__.py
│   │   └── settings.py           # Configuration management (pydantic-based)
│   │
│   ├── common/                   # Shared utilities
│   │   ├── __init__.py
│   │   ├── logger.py             # Logging setup with rotation
│   │   ├── http_client.py        # HTTP client with retry logic
│   │   ├── database.py           # PostgreSQL connection management
│   │   ├── parser.py             # HTML parsing utilities
│   │   └── base_scraper.py       # Abstract base classes for scrapers
│   │
│   ├── mentors/                  # Mentor scraper module
│   │   ├── __init__.py
│   │   └── scraper.py            # MentorPathScraper implementation
│   │
│   ├── courses/                  # Course scraper module
│   │   ├── __init__.py
│   │   └── scraper.py            # CoursePathScraper implementation
│   │
│   ├── roadmaps/                 # Roadmap scraper module
│   │   ├── __init__.py
│   │   └── scraper.py            # RoadmapPathScraper implementation
│   │
│   ├── certifications/           # Certification scraper module
│   │   ├── __init__.py
│   │   └── scraper.py            # CertificationPathScraper implementation
│   │
│   └── careers/                  # Career scraper module
│       ├── __init__.py
│       └── scraper.py            # CareerPathScraper implementation
│
├── tests/                        # Test suite
│   ├── __init__.py
│   ├── unit/                     # Unit tests
│   │   ├── __init__.py
│   │   ├── test_http_client.py
│   │   └── test_parser.py
│   └── integration/              # Integration tests
│       └── __init__.py
│
├── logs/                         # Application logs (auto-created)
│
├── docs/                         # Documentation (future)
│
├── pyproject.toml               # Project configuration
├── pytest.ini                   # Pytest configuration
├── init_db.py                   # Database schema initialization
├── .env.example                 # Environment variables template
├── .gitignore                   # Git ignore patterns
├── QUICKSTART.md                # Quick start guide
├── INSTALL.md                   # Installation instructions
├── README.md                    # Full documentation
└── ARCHITECTURE.md              # This file

---

# Core Components
# ===============

## 1. Configuration System (src/config/settings.py)
---
Purpose: Centralized configuration management

Features:
  • Pydantic-based validation
  • Environment variable support
  • Nested configuration for subsystems
  • Production/development modes

Usage:
  from src.config.settings import settings
  
  print(settings.database.host)          # Database config
  print(settings.scraper.request_timeout) # Scraper config
  print(settings.is_production)          # Environment check

---

## 2. Logging System (src/common/logger.py)
---
Purpose: Unified logging with file rotation and console colors

Features:
  • Rotating file handlers
  • Colored console output
  • Configurable log levels
  • Singleton logger instances

Usage:
  from src.common import get_logger
  
  logger = get_logger(__name__)
  logger.info("Operation completed")
  logger.error("An error occurred")

---

## 3. HTTP Client (src/common/http_client.py)
---
Purpose: Advanced HTTP requests with retry logic

Features:
  • Automatic retry with exponential backoff
  • Request rate limiting
  • Connection pooling
  • Custom headers and user agents
  • Proxy support (configurable)

Usage:
  from src.common import HTTPClient
  
  with HTTPClient(base_url="https://example.com") as client:
      response = client.get("/api/data")
      data = response.json()

---

## 4. Database Management (src/common/database.py)
---
Purpose: PostgreSQL connection pooling and query execution

Features:
  • Connection pooling (ThreadedConnectionPool)
  • Context managers for safe connections
  • Automatic commit/rollback
  • Query execution with retry on failure

Usage:
  from src.common.database import db
  
  with db.get_cursor() as cursor:
      cursor.execute("SELECT * FROM mentors")
      results = cursor.fetchall()

---

## 5. HTML Parser (src/common/parser.py)
---
Purpose: Utilities for HTML parsing and data extraction

Features:
  • CSS selector support
  • Text cleaning and normalization
  • Attribute extraction
  • Table parsing
  • Email and number extraction
  • URL resolution (relative → absolute)

Usage:
  from src.common import Parser
  
  soup = Parser.parse_html(html_content)
  text = Parser.extract_text(element)
  links = Parser.extract_links(soup, base_url)

---

## 6. Base Scraper (src/common/base_scraper.py)
---
Purpose: Abstract base classes for all scrapers

Features:
  • Abstract methods for scrape() and parse_item()
  • Statistics tracking (scraped_count, error_count)
  • Resource management
  • Shared HTTP client and parser

Usage:
  from src.common.base_scraper import BaseScraper
  
  class CustomScraper(BaseScraper):
      def scrape(self):
          # Implementation here
          pass
      
      def parse_item(self, html):
          # Parse individual item
          pass

---

## 7. Module Scrapers (src/*/scraper.py)
---
Purpose: Specific implementations for each data type

Modules:
  • MentorPathScraper (src/mentors/)
  • CoursePathScraper (src/courses/)
  • RoadmapPathScraper (src/roadmaps/)
  • CertificationPathScraper (src/certifications/)
  • CareerPathScraper (src/careers/)

Features:
  • HTML selector-based parsing
  • Data validation
  • Error handling
  • Pagination support (some)

---

## 8. Orchestrator (src/main.py)
---
Purpose: Coordinates all scraping operations

Features:
  • Sequential execution of all scrapers
  • Statistics aggregation
  • Error tracking
  • Database storage
  • Comprehensive logging
  • Duration timing

Usage:
  from src.main import ScraperOrchestrator
  
  orchestrator = ScraperOrchestrator()
  report = orchestrator.scrape_all()
  print(f"Items: {report['statistics']['total_items']}")

---

# Data Flow
# =========

1. USER INITIATES SCRAPING
   └─> python -m src.main

2. ORCHESTRATOR STARTS
   └─> ScraperOrchestrator.scrape_all()

3. FOR EACH DATA TYPE (Mentors, Courses, etc.):
   ├─> Scraper.scrape()
   ├─> HTTP Client.get(url)
   ├─> Parser.parse_html(response.text)
   ├─> For each item:
   │   ├─> parse_item(html)
   │   ├─> Validate data
   │   └─> Append to results
   └─> Return scraped items

4. SAVE TO DATABASE
   ├─> DatabaseManager.get_cursor()
   ├─> Execute INSERT statements
   └─> Commit transaction

5. GENERATE REPORT
   ├─> Calculate statistics
   ├─> Log summary
   └─> Return results

---

# Configuration Flow
# ==================

1. Load Environment Variables
   └─> .env file or OS environment

2. Parse Settings
   └─> src/config/settings.py (Pydantic validation)

3. Use in Components
   ├─> DatabaseSettings → create connection pool
   ├─> ScraperSettings → configure HTTP client
   ├─> LoggingSettings → setup file handlers
   └─> Global settings instance → available everywhere

---

# Error Handling Strategy
# =======================

1. HTTP REQUEST ERRORS
   └─> Automatic retry with exponential backoff
       (Tenacity library)

2. PARSING ERRORS
   └─> Log error, record in statistics
       Continue with next item

3. DATABASE ERRORS
   └─> Rollback transaction
       Log error, continue

4. CRITICAL ERRORS
   └─> Log fatal error
       Return exit code 2

---

# Performance Features
# ====================

1. CONNECTION POOLING
   └─> PostgreSQL ThreadedConnectionPool
       Min: 1, Max: 10 (configurable)

2. RATE LIMITING
   └─> Delay between requests (1 second default)
       Prevents overwhelming target server

3. RETRY BACKOFF
   └─> Exponential backoff for retries
       max_wait_time: 300 seconds

4. HTTP SESSION REUSE
   └─> Single requests.Session
       Connection pooling at HTTP level

5. CONCURRENT REQUESTS
   └─> Configurable concurrent_requests
       Respect server limits

---

# Security Features
# =================

• User-Agent Rotation: Realistic browser user agents
• Rate Limiting: Respectful crawling behavior
• Connection Pooling: Efficient resource use
• Error Handling: Graceful degradation
• Logging: Comprehensive audit trail
• Environment Secrets: Credentials in .env only

---

# Extensibility Points
# ====================

1. ADD NEW SCRAPER
   ├─> Create src/newtype/ directory
   ├─> Inherit from BaseScraper
   ├─> Implement scrape() and parse_item()
   └─> Add to orchestrator

2. CUSTOMIZE PARSING
   ├─> Update HTML selectors in scraper classes
   ├─> Extend Parser class with custom methods
   └─> Add validation logic

3. DATABASE INTEGRATION
   ├─> Define schema in init_db.py
   ├─> Add INSERT logic to orchestrator
   └─> Create models/schemas as needed

4. ERROR HANDLING
   ├─> Extend HTTPClient retry logic
   ├─> Add custom exception handlers
   └─> Implement fallback strategies

---

# Testing Structure
# =================

tests/
├── unit/
│   ├── test_http_client.py
│   ├── test_parser.py
│   ├── test_database.py (future)
│   └── test_config.py (future)
│
└── integration/
    ├── test_mentors_scraper.py (future)
    └── test_orchestrator.py (future)

Run Tests:
  pytest tests/
  pytest tests/ --cov            # With coverage
  pytest tests/unit              # Only unit tests

---

# Deployment Checklist
# ====================

[ ] Environment variables configured (.env)
[ ] PostgreSQL database created and accessible
[ ] Tables initialized (python init_db.py)
[ ] Dependencies installed (pip install -e .)
[ ] Tests pass (pytest tests/)
[ ] Logs directory exists and is writable
[ ] HTML selectors verified for current site
[ ] Rate limits appropriate for target server
[ ] Error handling covers edge cases
[ ] Database backups configured
[ ] Monitoring/alerting setup

---

# Quick Reference
# ================

COMMON TASKS:

Install:
  pip install -e ".[dev]"

Configure:
  cp .env.example .env
  # Edit .env

Initialize Database:
  python init_db.py

Run Scraper:
  python -m src.main

Run Tests:
  pytest tests/

Check Logs:
  tail -f logs/src.main.log

Debug Single Scraper:
  python -c "from src.mentors import MentorPathScraper; \
             s = MentorPathScraper(); \
             print(len(s.scrape()))"

---

# Documentation References
# =========================

README.md       → Full documentation and features
QUICKSTART.md   → Get started in 5 minutes
INSTALL.md      → Detailed installation guide
ARCHITECTURE.md → This file (system design)

---

# Version Info
# ============

Project: MentorPath Scraper
Version: 1.0.0
Python: 3.8+
Dependencies: See pyproject.toml
Last Updated: 2024

---

For detailed information on any component, refer to the docstrings in the source code.
Each module and class includes comprehensive documentation.

Questions? Check the relevant source file or README.md for answers.
"""

# Architecture visualization (ASCII diagram)
#
# ┌─────────────────────────────────────────────────────┐
# │              USER / AUTOMATION                      │
# └────────────────────┬────────────────────────────────┘
#                      │
#                      ▼
# ┌─────────────────────────────────────────────────────┐
# │         ScraperOrchestrator (main.py)               │
# │  ┌──────────┬──────────┬──────────┬──────────────┐  │
# │  ▼          ▼          ▼          ▼              ▼  │
# │ Mentors  Courses  Roadmaps  Certifications  Careers │
# └─────────────────────────────────────────────────────┘
#                      │
#        ┌─────────────┼─────────────┐
#        ▼             ▼             ▼
#   ┌─────────────┬────────────┬──────────────┐
#   │  HTTP       │  Parser    │  Logger      │
#   │  Client     │ (BeautifulS│              │
#   │ (Requests)  │  oup)      │              │
#   └─────────────┴────────────┴──────────────┘
#        │
#        ▼
#   ┌─────────────────────────────────────────────────┐
#   │     Database Manager (PostgreSQL)               │
#   │  ┌──────────────────────────────────────────┐  │
#   │  │  Connection Pool (ThreadedConnectionPool)│  │
#   │  └──────────────────────────────────────────┘  │
#   └─────────────────────────────────────────────────┘
#


print(__doc__)
