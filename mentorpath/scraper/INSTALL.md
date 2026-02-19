# Installation and Setup Guide

## System Requirements

- Python 3.8 or higher
- PostgreSQL 10 or higher
- pip (Python package manager)
- Windows, macOS, or Linux

## Step-by-Step Installation

### 1. Clone or Navigate to Project

```bash
cd c:\Projects\SGP-Final\mentorpath\scraper
```

### 2. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Project and Dependencies

```bash
# Development install (recommended)
pip install -e ".[dev]"

# Or production install
pip install -e .
```

### 4. Configure Environment

```bash
# Copy example environment file
cp .env.example .env

# Edit .env with your settings
# Required: DB_PASSWORD and other credentials
```

### 5. Initialize Database

```bash
python init_db.py
```

This creates the required PostgreSQL tables.

## Configuration

### Database Configuration

Edit `.env` and set:
```
DB_HOST=localhost          # PostgreSQL host
DB_PORT=5432              # PostgreSQL port
DB_USER=postgres          # Database user
DB_PASSWORD=your_password # Database password
DB_DATABASE=mentorpath    # Database name
```

### Scraper Configuration

```
SCRAPER_REQUEST_TIMEOUT=30        # Request timeout (seconds)
SCRAPER_MAX_RETRIES=3             # Retry attempts
SCRAPER_RATE_LIMIT_DELAY=1.0      # Delay between requests (seconds)
SCRAPER_CONCURRENT_REQUESTS=5     # Max concurrent requests
```

### Logging Configuration

```
LOG_LEVEL=INFO             # DEBUG, INFO, WARNING, ERROR
LOG_DIR=./logs             # Log file directory
```

## First Run

### 1. Test Configuration

```bash
python -c "from src.config.settings import settings; print('✓ Configuration loaded')"
```

### 2. Test Database Connection

```bash
python -c "from src.common.database import db; print('✓ Database connected')"
```

### 3. Run Scraper

```bash
python -m src.main
```

## Upgrading

To update dependencies:
```bash
pip install --upgrade -e .
```

## Troubleshooting Installation

### PostgreSQL Connection Error
```bash
# Check PostgreSQL is running
# Windows:
net start PostgreSQL

# macOS:
brew services start postgresql

# Linux:
sudo systemctl start postgresql
```

### Permission Denied on macOS/Linux
```bash
# Make scripts executable
chmod +x venv/bin/activate
```

### Module Not Found
```bash
# Ensure virtual environment is activated
# Windows:
venv\Scripts\activate

# macOS/Linux:
source venv/bin/activate

# Reinstall package
pip install -e .
```

### Database Already Exists
```bash
# The init_db.py script uses CREATE TABLE IF NOT EXISTS
# It's safe to run multiple times
```

## Next Steps

After successful installation:

1. Review [QUICKSTART.md](./QUICKSTART.md) for usage examples
2. Check [README.md](./README.md) for full documentation
3. Examine scraper classes in `src/` for customization
4. Update HTML selectors for your target website
5. Configure database schema for your needs

## Support

If you encounter issues:

1. Check the [Troubleshooting](./README.md#troubleshooting) section in README
2. Review log files in `logs/` directory
3. Verify all configuration values in `.env`
4. Ensure PostgreSQL is running and accessible
