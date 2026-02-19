# Quick Command Reference

## 🚀 RUN THE SCRAPER (Different Methods)

### Method 1: Windows Batch Script (Easiest for Windows)
```batch
cd c:\Projects\SGP-Final\mentorpath\scraper
run.bat                    # Run all scrapers
run.bat mentors           # Run mentors only
run.bat list              # List available scrapers
run.bat help              # Show help
```

### Method 2: Linux/Mac Shell Script (Easiest for Linux/Mac)
```bash
cd ~/Projects/SGP-Final/mentorpath/scraper
chmod +x run.sh           # Make executable (first time only)
./run.sh                  # Run all scrapers
./run.sh mentors         # Run mentors only
./run.sh list            # List scrapers
./run.sh help            # Show help
```

### Method 3: Direct Python (All Platforms)
```bash
cd c:\Projects\SGP-Final\mentorpath\scraper

# Run all scrapers
python run_all_scrapers.py

# Run specific scraper
python run_all_scrapers.py --scraper mentors

# List available scrapers
python run_all_scrapers.py --list

# Skip pipeline (collect only)
python run_all_scrapers.py --no-pipeline

# Save to JSON file
python run_all_scrapers.py --output results.json

# Enable verbose logging
python run_all_scrapers.py --verbose
```

---

## 🔧 SETUP COMMANDS (One-Time)

```bash
# 1. Navigate to scraper
cd c:\Projects\SGP-Final\mentorpath\scraper

# 2. Install Python dependencies
pip install -r requirements.txt

# 3. Install Playwright browsers
playwright install chromium

# 4. Create .env file (copy from .env.example and customize)
copy .env.example .env

# 5. Start MongoDB (in another terminal)
mongod
```

---

## 📋 UTILITIES & GUIDES

```bash
# Quick start interactive guide
python quick_start.py

# View usage examples
python examples.py

# View full documentation
# Open SCRAPER_WORKFLOW.md

# View implementation summary  
# Open IMPLEMENTATION_SUMMARY.md
```

---

## 🔍 VERIFICATION COMMANDS

```bash
# Check Python version
python --version

# Check if dependencies installed
pip list | findstr beautifulsoup4

# Check if Playwright installed
python -c "import playwright; print(playwright.__version__)"

# Check MongoDB connection
mongosh mentorpath
```

---

## 📊 MONGODB COMMANDS

```bash
# Connect to database
mongosh mentorpath

# List all mentors
db.mentors.find().pretty()

# Count mentors
db.mentors.countDocuments()

# Find by institution
db.mentors.find({"institution": "IIT Bombay"})

# Find by domain
db.mentors.find({"domain": "AI/ML"})

# Find by email
db.mentors.findOne({"email": "user@iitb.ac.in"})

# Update mentor
db.mentors.updateOne(
  {"email": "user@iitb.ac.in"},
  {"$set": {"isActive": false}}
)

# Delete multiple mentors
db.mentors.deleteMany({"source": "test_scraper"})

# Get statistics
db.mentors.countDocuments()
db.mentors.aggregate([{"$group": {"_id": "$domain", "count": {"$sum": 1}}}])
```

---

## 📝 LOG COMMANDS

```bash
# View live logs (Linux/Mac)
tail -f logs/mentorpath_scraper.log

# View last 50 lines
tail -50 logs/mentorpath_scraper.log

# Search logs for errors
grep ERROR logs/mentorpath_scraper.log

# Search logs for specific institution
grep "IIT Bombay" logs/mentorpath_scraper.log

# View log file size
ls -lh logs/mentorpath_scraper.log
```

---

## 🐛 TROUBLESHOOTING COMMANDS

```bash
# Test Python imports
python -c "from src.mentors.iitb_scraper import run; print('✓ Import OK')"

# Test MongoDB connection
python -c "from src.common.database import db; print(db.client.admin.command('ping'))"

# Run scraper with debug info
python -c "import logging; logging.basicConfig(level=logging.DEBUG); from src.mentors.iitb_scraper import run; run()"

# Test individual components
python -m src.mentors.iitb_scraper
python -m src.mentors.run_mentors
python -m src.pipelines.mentor_pipeline
```

---

## 💾 FILE MANAGEMENT

```bash
# Create logs directory
mkdir logs

# Clear old logs
rm logs/*.log

# Backup database
mongodump --db mentorpath --out backup_mentorpath

# Restore database
mongorestore --db mentorpath backup_mentorpath/mentorpath
```

---

## 🔄 SCHEDULED RUNS (Examples)

### Windows Task Scheduler
```batch
# Create batch file: scraper_task.bat
@echo off
cd c:\Projects\SGP-Final\mentorpath\scraper
python run_all_scrapers.py --output logs\result_%date%_%time%.json
```

### Linux Cron
```bash
# Add to crontab
0 2 * * * cd /home/user/Projects/SGP-Final/mentorpath/scraper && python run_all_scrapers.py

# Edit crontab
crontab -e

# View cron logs
sudo journalctl -u cron --since today
```

---

## 🌐 BACKEND INTEGRATION (Example)

### Express.js Route
```javascript
// routes/scraper.js
router.post('/scrape', async (req, res) => {
  const { spawn } = require('child_process');
  const scraper = spawn('python', ['run_all_scrapers.py']);
  
  scraper.on('close', (code) => {
    if (code === 0) res.json({status: 'success'});
    else res.status(500).json({status: 'failed'});
  });
});
```

---

## 📊 PERFORMANCE BENCHMARKS

| Operation | Time | Details |
|-----------|------|---------|
| IITB Scrape | 5-10 min | Depends on network |
| Pipeline (100 records) | 2-5 sec | Validation + normalization |
| Database Insert (100 records) | 1-2 sec | Batch insert |
| **Total (Full Run)** | **5-15 min** | Complete workflow |

---

## ⚡ QUICK REFERENCE

```
User wants to...          → Run this command
═════════════════════════════════════════════════════════════
Scrape all data          → python run_all_scrapers.py
Run mentors only         → python run_all_scrapers.py --scraper mentors
See what scrapers exist  → python run_all_scrapers.py --list
Save results to file     → python run_all_scrapers.py --output out.json
Skip data pipeline       → python run_all_scrapers.py --no-pipeline
View quick guide         → python quick_start.py
See code examples        → python examples.py
Check logs               → tail -f logs/mentorpath_scraper.log
Query MongoDB            → mongosh mentorpath
```

---

## 🎯 TYPICAL WORKFLOW

```
1. Install & Setup (One-time)
   ├─ pip install -r requirements.txt
   ├─ playwright install chromium
   ├─ Create .env from .env.example
   └─ Start MongoDB (mongod)

2. Run Scraper
   └─ python run_all_scrapers.py

3. Verify Results
   ├─ Check logs
   ├─ Query MongoDB
   └─ Review statistics

4. (Optional) Integrate with Backend
   └─ Call from Express routes
```

---

## 📞 HELP

- Full docs: `SCRAPER_WORKFLOW.md`
- Summary: `IMPLEMENTATION_SUMMARY.md`
- Examples: `examples.py`
- Quick help: `python quick_start.py`

---

**Last Updated**: February 19, 2026
