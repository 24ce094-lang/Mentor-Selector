# MentorPath Scraper - Quick Reference Card

## Installation (Copy & Paste)

```bash
cd c:\Projects\SGP-Final\mentorpath\scraper
python -m venv venv
venv\Scripts\activate
pip install -e ".[dev]"
copy .env.example .env
# Edit .env with your database password
python init_db.py
```

## Run Scraper

```bash
python -m src.main
```

## Environment Variables (Key Settings)

```env
# Database
DB_HOST=localhost
DB_PORT=5432
DB_USER=postgres
DB_PASSWORD=your_password_here
DB_DATABASE=mentorpath

# Scraper
SCRAPER_REQUEST_TIMEOUT=30
SCRAPER_MAX_RETRIES=3
SCRAPER_RATE_LIMIT_DELAY=1.0

# Logging
LOG_LEVEL=INFO
LOG_DIR=./logs
```

## Common Commands

| Task | Command |
|------|---------|
| Run scraper | `python -m src.main` |
| Initialize DB | `python init_db.py` |
| Run tests | `pytest tests/` |
| Run with coverage | `pytest tests/ --cov` |
| Format code | `black .` |
| Check style | `flake8` |
| Type check | `mypy src/` |

## Code Examples

### Use HTTP Client

```python
from src.common import HTTPClient

client = HTTPClient(base_url="https://example.com")
response = client.get("/api/data")
client.close()
```

### Use Parser

```python
from src.common import Parser

soup = Parser.parse_html(html_content)
text = Parser.extract_text(element)
email = Parser.extract_emails(text)
```

### Use Database

```python
from src.common.database import db

with db.get_cursor() as cursor:
    cursor.execute("SELECT * FROM mentors")
    results = cursor.fetchall()
```

### Use Logger

```python
from src.common import get_logger

logger = get_logger(__name__)
logger.info("Something happened")
logger.error("An error occurred")
```

### Run Individual Scraper

```python
from src.mentors import MentorPathScraper

scraper = MentorPathScraper()
mentors = scraper.scrape()
scraper.close()

print(f"Scraped {len(mentors)} mentors")
```

### Use Orchestrator

```python
from src.main import ScraperOrchestrator

orchestrator = ScraperOrchestrator()
report = orchestrator.scrape_all()

print(f"Items: {report['statistics']['total_items']}")
print(f"Duration: {report['statistics']['duration_seconds']}")
```

## File Locations

| Purpose | File |
|---------|------|
| Configuration | `src/config/settings.py` |
| HTTP Client | `src/common/http_client.py` |
| Database | `src/common/database.py` |
| Logging | `src/common/logger.py` |
| Parser | `src/common/parser.py` |
| Base Classes | `src/common/base_scraper.py` |
| Mentors | `src/mentors/scraper.py` |
| Courses | `src/courses/scraper.py` |
| Roadmaps | `src/roadmaps/scraper.py` |
| Certifications | `src/certifications/scraper.py` |
| Careers | `src/careers/scraper.py` |
| Main App | `src/main.py` |
| Tests | `tests/unit/` and `tests/integration/` |
| Logs | `logs/` (auto-created) |

## Documentation Files

| Document | Purpose |
|----------|---------|
| README.md | Full reference documentation |
| QUICKSTART.md | Get started in 5 minutes |
| INSTALL.md | Detailed installation guide |
| ARCHITECTURE.md | System design documentation |
| DELIVERY_SUMMARY.md | What was delivered |
| QUICKREF.md | This file |

## Log Files

Logs are created in `logs/` directory with rotation:
- `logs/src.main.log` - Main orchestrator
- `logs/src.mentors.scraper.log` - Mentor scraper
- `logs/src.courses.scraper.log` - Course scraper
- `logs/src.common.http_client.log` - HTTP operations
- etc.

View logs:
```bash
# Recent entries
type logs\src.main.log

# Follow in real-time
get-content logs\src.main.log -Wait -Tail 20
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError` | Run: `pip install -e .` |
| Database connection error | Check `.env` credentials and PostgreSQL running |
| Import errors | Ensure virtual environment activated |
| No scraper output | Check `LOG_LEVEL=DEBUG` in .env and review logs |
| Slow performance | Increase `SCRAPER_RATE_LIMIT_DELAY` |
| 429 Rate Limit errors | Increase `SCRAPER_RATE_LIMIT_DELAY` |

## Key Classes

```python
# Configuration
from src.config import settings

# Logging
from src.common import get_logger, LoggerSetup

# HTTP
from src.common import HTTPClient

# Database
from src.common import db, DatabaseManager

# Parsing
from src.common import Parser

# Base Classes
from src.common.base_scraper import BaseScraper

# Scrapers
from src.mentors import MentorPathScraper
from src.courses import CoursePathScraper
from src.roadmaps import RoadmapPathScraper
from src.certifications import CertificationPathScraper
from src.careers import CareerPathScraper

# Orchestrator
from src.main import ScraperOrchestrator
```

## Project Structure at a Glance

```
scraper/
├── src/
│   ├── main.py (ENTRY POINT)
│   ├── config/ (SETTINGS)
│   ├── common/ (UTILITIES)
│   └── [mentors, courses, roadmaps, certifications, careers]/ (SCRAPERS)
├── tests/
│   ├── unit/ (UNIT TESTS)
│   └── integration/ (INTEGRATION TESTS)
├── logs/ (AUTO-CREATED)
├── init_db.py (DATABASE SETUP)
├── pyproject.toml (DEPENDENCIES)
└── .env.example (CONFIGURATION TEMPLATE)
```

## Performance Tips

1. **Reduce Rate Limit for Speed**
   ```env
   SCRAPER_RATE_LIMIT_DELAY=0.5
   ```

2. **Increase Concurrency**
   ```env
   SCRAPER_CONCURRENT_REQUESTS=10
   ```

3. **Expand Connection Pool**
   ```env
   DB_POOL_SIZE=20
   ```

4. **Optimize Retries**
   ```env
   SCRAPER_MAX_RETRIES=2
   SCRAPER_RETRY_BACKOFF_FACTOR=1.5
   ```

## Monitoring

Check scraping progress:
```bash
# Watch logs in real-time
get-content logs\src.main.log -Wait -Tail 50

# Check specific scraper
get-content logs\src.mentors.scraper.log
```

## Database Queries

```sql
-- Count items scraped
SELECT 
  (SELECT COUNT(*) FROM mentors) as mentors,
  (SELECT COUNT(*) FROM courses) as courses,
  (SELECT COUNT(*) FROM roadmaps) as roadmaps,
  (SELECT COUNT(*) FROM certifications) as certifications,
  (SELECT COUNT(*) FROM careers) as careers;

-- View recent items
SELECT * FROM mentors ORDER BY created_at DESC LIMIT 10;
```

## Development Workflow

```bash
# 1. Activate environment
venv\Scripts\activate

# 2. Make code changes
# ... edit files ...

# 3. Run tests
pytest tests/

# 4. Check code quality
black src/
flake8 src/
mypy src/

# 5. Run scraper
python -m src.main

# 6. Check logs
get-content logs\src.main.log -Tail 30
```

## Next Steps

1. Read **README.md** for comprehensive documentation
2. Follow **QUICKSTART.md** to get started
3. Check **ARCHITECTURE.md** for design details
4. Customize HTML selectors in scraper files
5. Configure production `.env` settings
6. Deploy to production environment

---

**Last Updated**: 2024
**Project**: MentorPath Scraper v1.0.0
**Python**: 3.8+
