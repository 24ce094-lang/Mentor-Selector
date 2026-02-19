# Quick Start Guide

## Installation

### 1. Create Virtual Environment
```bash
cd c:\Projects\SGP-Final\mentorpath\scraper
python -m venv venv
venv\Scripts\activate
```

### 2. Install Dependencies
```bash
pip install -e .
```

### 3. Setup Environment
```bash
copy .env.example .env
# Edit .env with your PostgreSQL credentials and settings
```

### 4. Initialize Database
```bash
python init_db.py
```

## Running the Scraper

### Basic Usage
```bash
python -m src.main
```

### Using Individual Scrapers
```python
from src.mentors import MentorPathScraper

scraper = MentorPathScraper()
mentors = scraper.scrape()
scraper.close()

print(f"Scraped {len(mentors)} mentors")
```

### Using Orchestrator
```python
from src.main import ScraperOrchestrator

orchestrator = ScraperOrchestrator()
report = orchestrator.scrape_all()
print(f"Total items: {report['statistics']['total_items']}")
```

## Configuration

Edit `.env` file to configure:
- Database connection (DB_HOST, DB_PORT, etc.)
- Scraper behavior (timeouts, retries, rate limits)
- Logging level and location
- Target URLs

## Project Structure

```
scraper/
├── src/
│   ├── config/          # Settings and configuration
│   ├── common/          # Shared utilities
│   ├── mentors/         # Mentor scraper
│   ├── courses/         # Course scraper
│   ├── roadmaps/        # Roadmap scraper
│   ├── certifications/  # Certification scraper
│   ├── careers/         # Career scraper
│   └── main.py         # Main orchestrator
├── tests/              # Unit and integration tests
├── logs/               # Application logs
├── init_db.py          # Database initialization
├── pyproject.toml      # Project configuration
└── README.md           # Full documentation
```

## Key Features

✓ **Modular Design**: Each data type has its own scraper
✓ **Robust Error Handling**: Automatic retries with exponential backoff
✓ **Rate Limiting**: Throttles requests to be respectful
✓ **Database Integration**: PostgreSQL with connection pooling
✓ **Comprehensive Logging**: Rotating logs with color output
✓ **Environment Configuration**: Easy setup via .env file
✓ **Production Ready**: Error tracking and statistics

## Development

### Run Tests
```bash
pip install -e ".[dev]"
pytest tests/
```

### Code Quality
```bash
black .
flake8
isort .
```

## Troubleshooting

### Database Connection Error
- Check DB_HOST, DB_PORT, DB_USER, DB_PASSWORD in .env
- Ensure PostgreSQL is running
- Verify database exists

### Import Errors
- Ensure virtual environment is activated
- Run `pip install -e .` in project root

### No Output from Scraper
- Check logs in `logs/` directory
- Verify website URL in settings
- Check HTML selectors match current site structure

## Next Steps

1. Update HTML selectors in scraper classes to match your target website
2. Configure database tables and storage logic
3. Test individual scrapers
4. Run full orchestration
5. Monitor logs for issues
6. Configure production .env settings

For detailed documentation, see [README.md](../README.md)
