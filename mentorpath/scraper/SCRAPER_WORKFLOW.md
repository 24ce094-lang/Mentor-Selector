# MentorPath Scraper - Unified Workflow Guide

## Overview

This is a complete, production-ready scraper system for the MentorPath application. It follows a modular, scalable architecture allowing easy addition of new scraper sources.

## Architecture & Workflow

```
┌─────────────────────────────────────────────────────────┐
│         run_all_scrapers.py (Main Entry Point)          │
│                 (Single Command)                         │
└─────────────────────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────┐
│              MentorCollector (run_mentors.py)           │
│        Orchestrates all mentor scrapers                │
└─────────────────────────────────────────────────────────┘
                         ↓
         ┌──────────────┬──────────────┐
         ↓              ↓              ↓
    ┌─────────┐  ┌────────┐  ┌──────────┐
    │ iitb    │  │ iitd   │  │  bits    │
    │scraper  │  │scraper │  │ scraper  │
    └─────────┘  └────────┘  └──────────┘
    (Implemented) (Future)   (Future)
         ↓              ↓              ↓
         └──────────────┬──────────────┘
                        ↓
         ┌──────────────────────────────┐
         │   Raw JSON Data Collection   │
         └──────────────────────────────┘
                        ↓
         ┌──────────────────────────────┐
         │ MentorPipeline (Pipeline)    │
         │  • Validate Records          │
         │  • Normalize Data            │
         │  • Deduplicate              │
         └──────────────────────────────┘
                        ↓
         ┌──────────────────────────────┐
         │     MongoDB Storage          │
         │  • Insert New Records        │
         │  • Update Existing           │
         │  • Track Statistics         │
         └──────────────────────────────┘
```

## File Structure

```
scraper/
├── run_all_scrapers.py                 # Main entry point (single command)
├── requirements.txt                     # Python dependencies
├── src/
│   ├── mentors/
│   │   ├── iitb_scraper.py            # IIT Bombay faculty scraper
│   │   ├── run_mentors.py             # Mentor collection orchestrator
│   │   ├── scraper.py                 # Legacy mentor scraper
│   │   └── __init__.py
│   ├── pipelines/
│   │   ├── mentor_pipeline.py         # Data validation & normalization
│   │   └── __init__.py
│   ├── common/
│   │   ├── logger.py                  # Logging utility
│   │   ├── database.py                # MongoDB connection
│   │   ├── base_scraper.py            # Base scraper class
│   │   └── ...
│   ├── config/
│   │   ├── settings.py                # Configuration management
│   │   └── __init__.py
│   └── ...
└── ...
```

## Setup Instructions

### 1. Install Dependencies

```bash
cd c:\Projects\SGP-Final\mentorpath\scraper
pip install -r requirements.txt
```

### 2. Install Playwright Browsers

```bash
playwright install chromium
```

### 3. Configure Environment

Create a `.env` file in the scraper directory:

```env
# MongoDB Configuration
MONGODB_URI=mongodb://localhost:27017
MONGODB_DATABASE=mentorpath

# Logging
LOG_LEVEL=INFO
LOG_DIR=./logs

# Scraper Settings
SCRAPER_HEADLESS_BROWSER=true
SCRAPER_JAVASCRIPT_WAIT_TIME=10
SCRAPER_REQUEST_TIMEOUT=30
```

## Usage

### Run All Scrapers (Recommended)

```bash
# From scraper directory
python run_all_scrapers.py
```

### Run Specific Scraper

```bash
# Run only mentors scraper
python run_all_scrapers.py --scraper mentors

# Run IIT Bombay scraper directly
python -m src.mentors.iitb_scraper

# Run mentor collection
python -m src.mentors.run_mentors
```

### Additional Options

```bash
# List available scrapers
python run_all_scrapers.py --list

# Run without pipeline (collection only)
python run_all_scrapers.py --no-pipeline

# Save results to JSON
python run_all_scrapers.py --output results.json

# Verbose logging
python run_all_scrapers.py --verbose
```

## Detailed Workflow

### Step 1: Data Collection (iitb_scraper.py)

- Launches Playwright browser
- Fetches IITB CSE faculty page
- Parses faculty cards and profile URLs
- Visits each profile to extract:
  - Research interests
  - Email address
  - Designation
  - Joining year
- Classifies research domains using keyword matching
- Estimates experience level
- Returns JSON array of faculty records

**Example Output:**
```json
{
  "name": "Dr. John Doe",
  "profileUrl": "https://www.cse.iitb.ac.in/~johndoe",
  "institution": "IIT Bombay",
  "domain": "AI/ML",
  "expertise": ["machine learning", "deep learning"],
  "email": "johndoe@iitb.ac.in",
  "designation": "Assistant Professor",
  "experience": "8+ Years",
  "bio": "Faculty at IIT Bombay. Assistant Professor",
  "image": "",
  "source": "iitb_scraper",
  "scrapedAt": "2024-02-19T10:30:00"
}
```

### Step 2: Collection Orchestration (run_mentors.py)

- MentorCollector class manages all mentor scrapers
- Runs enabled scrapers sequentially
- Collects raw JSON from each scraper
- Aggregates results

**MentorCollector Methods:**
```python
collector = MentorCollector()

# Collect from all sources
records = collector.collect_from_all_sources()

# Enable/disable specific scrapers
collector.enable_scraper("IIT Bombay")
collector.disable_scraper("IIT Delhi")

# View status
scrapers = collector.list_scrapers()

# Get statistics
stats = collector.get_stats()
```

### Step 3: Data Pipeline (mentor_pipeline.py)

Pipeline processes each record:

1. **Validation** - Check required fields
   - name (required)
   - institution (required)
   - domain (required)
   - Validates data types

2. **Normalization** - Standardize data
   - Trim whitespace from strings
   - Convert expertise to list format
   - Ensure consistent field names
   - Add timestamps

3. **Deduplication** - Check for duplicates
   - Query by email (unique)
   - Query by name + institution
   - Update if exists, insert if new

4. **Storage** - Insert into MongoDB
   - Uses mentor_pipeline.insert_mentor()
   - Creates/updates in mentors collection
   - Tracks statistics

**Pipeline Methods:**
```python
pipeline = MentorPipeline()

# Process batch
stats = pipeline.process_batch(mentors_list)

# Validate single record
is_valid = pipeline.validate_mentor(mentor)

# Normalize record
normalized = pipeline.normalize_mentor(mentor)

# Check for duplicates
existing = pipeline.check_duplicate(mentor)

# Insert/Update
mentor_id = pipeline.insert_mentor(mentor)

# Get statistics
stats = pipeline.get_stats()
```

## Database Schema

### MongoDB - mentors Collection

```javascript
{
  _id: ObjectId,
  name: String,
  institution: String,
  domain: String,
  email: String,
  designation: String,
  experience: String,
  bio: String,
  profileUrl: String,
  image: String | null,
  expertise: [String],
  source: String,           // "iitb_scraper", "iitd_scraper", etc.
  scrapedAt: ISODate,
  createdAt: ISODate,
  updatedAt: ISODate,
  isActive: Boolean
}
```

## Adding New Scrapers

### Creating a New Mentor Scraper

1. **Create scraper file** (e.g., `iitd_scraper.py`):

```python
# src/mentors/iitd_scraper.py
from src.common.logger import get_logger

logger = get_logger(__name__)

def run():
    """Scrape IIT Delhi faculty."""
    logger.info("Scraping IIT Delhi...")
    
    records = [
        {
            "name": "Dr. Jane Smith",
            "profileUrl": "https://...",
            "institution": "IIT Delhi",
            "domain": "Systems",
            "expertise": ["distributed systems"],
            "email": "jsmith@iitd.ac.in",
            "designation": "Associate Professor",
            "experience": "10+ Years",
            "bio": "Faculty at IIT Delhi",
            "image": "",
            "source": "iitd_scraper"
        }
    ]
    
    return records
```

2. **Register in MentorCollector** (`src/mentors/run_mentors.py`):

```python
from src.mentors.iitd_scraper import run as run_iitd_scraper

class MentorCollector:
    def __init__(self):
        self.scrapers = [
            {
                "name": "IIT Bombay",
                "scraper": run_iitb_scraper,
                "enabled": True
            },
            {
                "name": "IIT Delhi",
                "scraper": run_iitd_scraper,
                "enabled": True  # Change to True when ready
            }
        ]
```

3. **Run the integrated system**:

```bash
python run_all_scrapers.py
```

## Error Handling & Logging

All operations log to `./logs/` directory:

```
logs/
├── mentorpath_scraper.log       # Main application log
├── iitb_scraper.log             # IIT Bombay scraper log
└── mentor_pipeline.log          # Pipeline operations log
```

View logs:
```bash
# Real-time logs
tail -f logs/mentorpath_scraper.log

# View errors only
grep ERROR logs/mentorpath_scraper.log
```

## Performance Characteristics

| Operation | Time | Details |
|-----------|------|---------|
| IITB Scraping | 5-10 min | Depends on bandwidth and server response |
| Data Normalization | < 1 sec | ~100 records/second |
| Database Insert | < 2 sec | Batch operations |
| **Total (Single Run)** | **5-15 min** | Complete pipeline |

## Troubleshooting

### Issue: Playwright browser not found

```bash
# Solution: Install Playwright browsers
playwright install chromium
```

### Issue: MongoDB connection failed

```bash
# Check MongoDB is running
mongod

# Verify connection settings in .env
# Default: mongodb://localhost:27017
```

### Issue: Timeout errors during scraping

```python
# Solution: Increase timeout in settings.py or .env
SCRAPER_REQUEST_TIMEOUT=60
SCRAPER_JAVASCRIPT_WAIT_TIME=20
```

### Issue: Permission denied on logs

```bash
# Solution: Create logs directory and set permissions
mkdir -p logs
chmod 755 logs
```

## Integration with MERN Stack

### Backend Integration (Express)

```javascript
// routes/mentors.js
const router = express.Router();

router.post('/scrape', async (req, res) => {
  try {
    // Trigger scraper via child process
    const { spawn } = require('child_process');
    const scraper = spawn('python', ['run_all_scrapers.py', '--scraper', 'mentors']);
    
    scraper.on('close', (code) => {
      if (code === 0) {
        res.json({ status: 'success', message: 'Scraping completed' });
      } else {
        res.status(500).json({ status: 'error', code });
      }
    });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

router.get('/mentors', async (req, res) => {
  const mentors = await db.collection('mentors').find({}).toArray();
  res.json(mentors);
});

module.exports = router;
```

### Frontend Integration (React)

```javascript
// MentorsList.jsx
import { useEffect, useState } from 'react';

export function MentorsList() {
  const [mentors, setMentors] = useState([]);
  const [loading, setLoading] = useState(false);

  const fetchMentors = async () => {
    const response = await fetch('/api/mentors');
    const data = await response.json();
    setMentors(data);
  };

  const triggerScraper = async () => {
    setLoading(true);
    const response = await fetch('/api/mentors/scrape', { method: 'POST' });
    const result = await response.json();
    
    if (result.status === 'success') {
      fetchMentors();
    }
    setLoading(false);
  };

  useEffect(() => {
    fetchMentors();
  }, []);

  return (
    <div>
      <button onClick={triggerScraper} disabled={loading}>
        {loading ? 'Scraping...' : 'Run Scraper'}
      </button>
      
      <ul>
        {mentors.map((mentor) => (
          <li key={mentor._id}>
            <h3>{mentor.name}</h3>
            <p>{mentor.domain}</p>
            <p>{mentor.institution}</p>
          </li>
        ))}
      </ul>
    </div>
  );
}
```

## Next Steps

1. ✅ Add more institution scrapers (IIT Delhi, BITS, NIT Rourkee)
2. ✅ Implement courses scraper integration
3. ✅ Add certificate scraper integration
4. ✅ Create admin dashboard for scraper management
5. ✅ Setup scheduled scraping (Cron/Task Scheduler)
6. ✅ Add email notifications on scrape completion

## Commands Summary

```bash
# Install dependencies
pip install -r requirements.txt
playwright install chromium

# Run all scrapers
python run_all_scrapers.py

# Run specific scraper
python run_all_scrapers.py --scraper mentors

# List available scrapers
python run_all_scrapers.py --list

# Save results
python run_all_scrapers.py --output results.json

# Direct module execution
python -m src.mentors.iitb_scraper
python -m src.mentors.run_mentors
python -m src.pipelines.mentor_pipeline
```

## Support & Documentation

- **Logger Help**: See `src/common/logger.py`
- **Database**: See `src/common/database.py`
- **Configuration**: See `src/config/settings.py`
- **Base Classes**: See `src/common/base_scraper.py`
