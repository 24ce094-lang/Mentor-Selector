# MentorPath Scraper

Production-grade web scraper for MentorPath platform with support for mentors, courses, roadmaps, certifications, and career data.

## Features

- **Modular Architecture**: Separate scrapers for different content types
- **Robust Error Handling**: Retry logic with exponential backoff
- **Rate Limiting**: Built-in request throttling
- **Database Integration**: PostgreSQL support with connection pooling
- **Comprehensive Logging**: Rotating file logs with colored console output
- **Configuration Management**: Environment-based settings
- **Production Ready**: Error tracking, statistics, and reporting

## Project Structure

```
mentorpath/scraper/
├── src/
│   ├── config/           # Configuration and settings
│   ├── common/           # Shared utilities
│   │   ├── logger.py     # Logging setup
│   │   ├── http_client.py # HTTP client with retry logic
│   │   ├── database.py   # Database management
│   │   ├── parser.py     # HTML parsing utilities
│   │   └── base_scraper.py # Base scraper classes
│   ├── mentors/          # Mentor scraper
│   ├── courses/          # Course scraper
│   ├── roadmaps/         # Roadmap scraper
│   ├── certifications/   # Certification scraper
│   ├── careers/          # Career scraper
│   └── main.py          # Main orchestrator
├── logs/                # Application logs
├── pyproject.toml       # Project configuration
├── .env.example         # Environment variables template
└── README.md           # This file
```

## Installation

### Prerequisites
- Python 3.8+
- PostgreSQL 10+
- pip or conda

### Setup

1. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -e .
```

Or with dev dependencies:
```bash
pip install -e ".[dev]"
```

3. Configure environment:
```bash
cp .env.example .env
# Edit .env with your settings
```

## Configuration

Configuration is managed through environment variables and the `settings.py` file.

### Key Settings

**Database:**
- `DB_HOST`: PostgreSQL host (default: localhost)
- `DB_PORT`: PostgreSQL port (default: 5432)
- `DB_USER`: Database user (default: postgres)
- `DB_PASSWORD`: Database password
- `DB_DATABASE`: Database name (default: mentorpath)

**Scraper:**
- `SCRAPER_REQUEST_TIMEOUT`: Request timeout in seconds (default: 30)
- `SCRAPER_MAX_RETRIES`: Maximum retry attempts (default: 3)
- `SCRAPER_RATE_LIMIT_DELAY`: Delay between requests in seconds (default: 1.0)
- `SCRAPER_HEADLESS_BROWSER`: Run browser headless (default: true)

**Logging:**
- `LOG_LEVEL`: Logging level - DEBUG, INFO, WARNING, ERROR (default: INFO)
- `LOG_DIR`: Log directory (default: ./logs)

## Usage

### Running the Scraper

```bash
python -m src.main
```

### Using Individual Scrapers

```python
from src.mentors import MentorPathScraper
from src.courses import CoursePathScraper

# Scrape mentors
mentor_scraper = MentorPathScraper()
mentors = mentor_scraper.scrape()
mentor_scraper.close()

# Scrape courses
course_scraper = CoursePathScraper()
courses = course_scraper.scrape()
course_scraper.close()
```

### Using the Orchestrator

```python
from src.main import ScraperOrchestrator

orchestrator = ScraperOrchestrator()
report = orchestrator.scrape_all()

print(f"Items scraped: {report['statistics']['total_items']}")
print(f"Errors: {report['statistics']['errors']}")
```

## Development

### Code Quality

Run linting and formatting:
```bash
black .
flake8
isort .
mypy .
```

### Testing

```bash
pytest
pytest --cov  # With coverage
```

### Building Documentation

```bash
sphinx-build -b html docs docs/_build
```

## Logging

Logs are written to both console and file:
- **Console**: Colored output for easy reading
- **File**: Detailed logs in `logs/` directory with rotation
- **Format**: Timestamp, logger name, level, message

Example log location: `logs/src.mentors.scraper.log`

## Error Handling

The scraper includes:
- Automatic retry with exponential backoff
- Rate limiting to avoid overwhelming servers
- Graceful error handling with detailed logging
- Connection pooling for database efficiency

## Database Schema

The scrapers expect the following PostgreSQL tables to exist:

```sql
-- Table templates - implement based on your needs
CREATE TABLE mentors (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    title VARCHAR(255),
    bio TEXT,
    rating DECIMAL,
    hourly_rate DECIMAL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE courses (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255),
    description TEXT,
    instructor VARCHAR(255),
    price DECIMAL,
    duration VARCHAR(100),
    level VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Similar tables for roadmaps, certifications, careers...
```

## Performance Tips

1. **Adjust Concurrency**: Modify `SCRAPER_CONCURRENT_REQUESTS` for your needs
2. **Connection Pool**: Tune `DB_POOL_SIZE` based on database limits
3. **Rate Limiting**: Set `SCRAPER_RATE_LIMIT_DELAY` appropriately
4. **Retry Logic**: Configure `SCRAPER_MAX_RETRIES` and backoff settings

## Troubleshooting

### Database Connection Failed
- Check `DB_HOST`, `DB_PORT`, and credentials in `.env`
- Ensure PostgreSQL server is running
- Verify database exists

### Rate Limit Errors (429)
- Increase `SCRAPER_RATE_LIMIT_DELAY`
- Reduce `SCRAPER_CONCURRENT_REQUESTS`
- Check if target website has scraping restrictions

### Missing Parser Output
- Check HTML selectors in scraper classes
- Verify website structure hasn't changed
- Review detailed logs in `logs/` directory

## License

MIT

## Support

For issues or questions, please create an issue in the project repository.
