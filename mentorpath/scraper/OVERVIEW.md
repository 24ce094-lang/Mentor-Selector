# MentorPath Scraper - Visual Overview

## 🏗️ System Architecture Diagram

```
┌────────────────────────────────────────────────────────────────┐
│                    USER / AUTOMATION                           │
│                  (python -m src.main)                          │
└─────────────────────────┬──────────────────────────────────────┘
                          │
                          ▼
┌────────────────────────────────────────────────────────────────┐
│              ScraperOrchestrator (main.py)                     │
│                                                                │
│  Coordinates all scraping phases and aggregates statistics    │
└─────────────┬────────────────────────────────────────┬────────┘
              │                                        │
    ┌─────────▼──────────┐                 ┌──────────▼──────┐
    │  PHASE 1-5         │                 │  DATABASE SAVE  │
    │  Execute Scrapers  │                 │  & REPORT       │
    │                    │                 │                 │
    │ ┌────────────────┐ │                 └────────────────┘
    │ │ MentorScraper  │ │
    │ │ CourseScraper  │ │
    │ │ RoadmapScraper │ │
    │ │ CertScraper    │ │
    │ │ CareerScraper  │ │
    │ └────┬───────────┘ │
    │      │             │
    │      ▼             │
    │  Each Scraper:    │
    │  1. GET URL       │
    │  2. PARSE HTML    │
    │  3. EXTRACT DATA  │
    │  4. STORE RESULTS │
    │  5. LOG STATS     │
    └─────────┬─────────┘
              │
    ┌─────────┴──────────────┬──────────────┬──────────────┐
    │                        │              │              │
    ▼                        ▼              ▼              ▼
┌─────────────┐        ┌──────────┐  ┌──────────┐  ┌──────────┐
│ HTTP Client │        │  Parser  │  │ Database │  │  Logger  │
│             │        │          │  │          │  │          │
│ • Retry     │        │ • Extract│  │ • Pooling│  │ • Rotate │
│ • Rate Limit│        │ • Clean  │  │ • Commit │  │ • Color  │
│ • Session   │        │ • Link   │  │ • Execute│  │ • File   │
│ • Proxy     │        │          │  │          │  │          │
└─────────────┘        └──────────┘  └──────────┘  └──────────┘
       │                    │              │              │
       └────────────┬───────┴──────────────┴──────────────┘
                    │
         ┌──────────▼──────────┐
         │ Settings/Config     │
         │ (Environment Vars)  │
         └─────────────────────┘
```

## 📊 Data Flow Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│  WEBSITE (MentorPath)                                           │
│  ├─ /mentors page                                              │
│  ├─ /courses page                                              │
│  ├─ /roadmaps page                                             │
│  ├─ /certifications page                                       │
│  └─ /careers page                                              │
└──────────────────┬────────────────────────────────────────────┘
                   │
                   │ HTTP Request
                   ▼
┌──────────────────────────────────┐
│  HTTP Client                     │
│  • Timeout: 30s                  │
│  • Retry: 3 attempts             │
│  • Rate limit: 1s/request        │
└──────────┬───────────────────────┘
           │
           │ HTML Response
           ▼
┌──────────────────────────────────┐
│  HTML Parser (BeautifulSoup)     │
│  • CSS selectors                 │
│  • Text extraction               │
│  • Attribute extraction          │
└──────────┬───────────────────────┘
           │
           │ Parsed Data
           ▼
    ┌──────────────────┐
    │ Data Validation  │
    │ • Clean text     │
    │ • Remove nulls   │
    └────────┬─────────┘
             │
             │ Valid Data
             ▼
┌──────────────────────────────────┐
│  Database Insert                 │
│  • Connection pool               │
│  • Batch insert                  │
│  • Auto-commit                   │
└──────────┬───────────────────────┘
           │
           ▼
┌──────────────────────────────────┐
│  PostgreSQL Database             │
│  ├─ mentors table                │
│  ├─ courses table                │
│  ├─ roadmaps table               │
│  ├─ certifications table         │
│  └─ careers table                │
└──────────────────────────────────┘

Parallel throughout:
                ▼
┌──────────────────────────────────┐
│  Logging System                  │
│  • Console (colored)             │
│  • File (rotating)               │
│  • Statistics tracking           │
└──────────────────────────────────┘
```

## 🎯 Module Dependency Diagram

```
                    ┌──────────┐
                    │ settings │
                    └─────┬────┘
                          │
        ┌─────────────────┼────────────────┐
        │                 │                │
        ▼                 ▼                ▼
    ┌────────┐      ┌──────────┐     ┌────────────┐
    │ logger │      │ database │     │http_client │
    └────────┘      └──────────┘     └────┬───────┘
        │                │                │
        │┌──────────────────────────┬─────┘
        ││                          │
        ▼▼                          ▼
    ┌────────────┐         ┌──────────┐
    │base_scraper├────────►│  parser  │
    └─┬────────┬─┘         └──────────┘
      │        │
  ┌───┴─┬──┬───┴───┬─────────┐
  │     │  │       │         │
  ▼     ▼  ▼       ▼         ▼
mentors courses roadmaps certs careers

         ▲
         │
         └─────────────┬──────────────┐
                       │              │
                  ┌────▼────┐   ┌────▼────┐
                  │main.py  │   │init_db.py│
                  │orchestr │   │database  │
                  │ator     │   │setup     │
                  └─────────┘   └──────────┘
```

## 📁 File Organization

```
scraper/ (Project Root)
│
├─ 📖 Documentation (4 guides)
│  ├─ README.md (Full Reference)
│  ├─ QUICKSTART.md (5 min start)
│  ├─ INSTALL.md (Setup guide)
│  └─ ARCHITECTURE.md (Design docs)
│
├─ ⚙️ Configuration
│  ├─ pyproject.toml (Dependencies)
│  ├─ pytest.ini (Tests)
│  ├─ .env.example (Settings)
│  └─ init_db.py (DB setup)
│
├─ 💻 Source Code (src/)
│  │
│  ├─ main.py (ENTRY POINT)
│  │
│  ├─ config/ (Settings)
│  │  └─ settings.py
│  │
│  ├─ common/ (Utilities - 6 modules)
│  │  ├─ logger.py
│  │  ├─ http_client.py
│  │  ├─ database.py
│  │  ├─ parser.py
│  │  └─ base_scraper.py
│  │
│  └─ [5 Scraper Modules]
│     ├─ mentors/
│     ├─ courses/
│     ├─ roadmaps/
│     ├─ certifications/
│     └─ careers/
│
├─ 🧪 Tests (tests/)
│  ├─ unit/ (Unit tests)
│  └─ integration/ (Integration tests)
│
└─ 📋 Runtime
   └─ logs/ (Auto-created log files)
```

## 🔄 Process Flow

```
START
  │
  ├─▶ Load Configuration (.env)
  │
  ├─▶ Initialize Logger
  │
  ├─▶ Create HTTP Client (with retry logic)
  │
  ├─▶ Initialize Database Connection Pool
  │
  ├─▶ Execute Scraping Phases:
  │   │
  │   ├─ Phase 1: Scrape Mentors
  │   │   ├─ GET mentors page
  │   │   ├─ Parse HTML
  │   │   ├─ Extract data
  │   │   └─ Store results
  │   │
  │   ├─ Phase 2: Scrape Courses
  │   │   └─ (Same as above)
  │   │
  │   ├─ Phase 3: Scrape Roadmaps
  │   │   └─ (Same as above)
  │   │
  │   ├─ Phase 4: Scrape Certifications
  │   │   └─ (Same as above)
  │   │
  │   └─ Phase 5: Scrape Careers
  │       └─ (Same as above)
  │
  ├─▶ Save Results to Database
  │
  ├─▶ Generate Report:
  │   ├─ Total items scraped
  │   ├─ Errors encountered
  │   ├─ Duration
  │   └─ Success status
  │
  ├─▶ Close Resources:
  │   ├─ Close HTTP clients
  │   ├─ Close DB connections
  │   └─ Close log handlers
  │
  └─▶ EXIT
      └─ Return status code (0=success, 1=warnings, 2=error)
```

## 🔐 Error Handling Strategy

```
┌─────────────────────────────────┐
│  Error Occurs                   │
└────────────────┬────────────────┘
                 │
         ┌───────▼─────────┐
         │  Error Type?    │
         └───┬───┬─────┬───┘
             │   │     │
      ┌──────┘   │     └────────┐
      │          │              │
      ▼          ▼              ▼
 HTTP Error  Parse Error  Database Error
      │          │              │
      │          ▼              ▼
      │      Log error      Rollback
      │      Record stats    Log error
      ▼      Continue        Record stats
   Retry      next item       Continue
   (with
  backoff)
      │
      ├─ Success ──┐
      │            ▼
      ├─ Fail ────► Log & continue
      │
      └─ Max retries ──► Log & skip item
                        Record error count
                        ▼
                    FINAL REPORT
                    Shows all errors
                    with details
```

## 💾 Database Schema Structure

```
PostgreSQL Database: mentorpath

┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│   mentors    │  │   courses    │  │  roadmaps    │
├──────────────┤  ├──────────────┤  ├──────────────┤
│ id (PK)      │  │ id (PK)      │  │ id (PK)      │
│ name         │  │ title        │  │ title        │
│ title        │  │ description  │  │ description  │
│ bio          │  │ instructor   │  │ difficulty   │
│ image_url    │  │ price        │  │ duration     │
│ rating       │  │ duration     │  │ milestones[] │
│ hourly_rate  │  │ level        │  │ skills[]     │
│ profile_url  │  │ image_url    │  │ image_url    │
│ expertise[]  │  │ rating       │  │ roadmap_url  │
│ created_at   │  │ students     │  │ created_at   │
│ updated_at   │  │ topics[]     │  │ updated_at   │
│              │  │ course_url   │  │              │
│              │  │ created_at   │  │              │
│              │  │ updated_at   │  │              │
└──────────────┘  └──────────────┘  └──────────────┘

┌──────────────────┐  ┌──────────────────┐
│ certifications   │  │     careers      │
├──────────────────┤  ├──────────────────┤
│ id (PK)          │  │ id (PK)          │
│ name             │  │ title            │
│ issuer           │  │ description      │
│ description      │  │ salary_range     │
│ duration         │  │ growth_rate      │
│ cost             │  │ industry         │
│ difficulty       │  │ level            │
│ prerequisites    │  │ required_skills[]│
│ image_url        │  │ recommended_[]   │
│ skills[]         │  │ career_url       │
│ cert_url         │  │ created_at       │
│ created_at       │  │ updated_at       │
│ updated_at       │  │                  │
└──────────────────┘  └──────────────────┘
```

## 🎛️ Configuration Hierarchy

```
                    ┌─────────────────┐
                    │  OS Environment │
                    │   Variables     │
                    └────────┬────────┘
                             │
                             ▼
              ┌──────────────────────────┐
              │   .env File (local)      │
              │  (overrides OS environ)  │
              └────────┬─────────────────┘
                       │
                       ▼
            ┌──────────────────────────┐
            │  Settings Class          │
            │  (pydantic validation)   │
            └────────┬─────────────────┘
                     │
        ┌────────────┼────────────┬──────────────┐
        │            │            │              │
        ▼            ▼            ▼              ▼
   ┌─────────┐  ┌────────┐  ┌──────────┐  ┌──────────┐
   │ Database│  │Scraper │  │ Logging  │  │ General  │
   │Settings │  │Settings│  │Settings  │  │Settings  │
   └─────────┘  └────────┘  └──────────┘  └──────────┘
        │            │            │              │
        └────────────┼────────────┼──────────────┘
                     │
        ┌────────────▼────────────┐
        │  All Components Use     │
        │  Validated Settings     │
        └────────────────────────┘
```

## ⚡ Performance Characteristics

```
Scraping Performance:

Request Timeline:
  Rate Limit Delay → HTTP Request → Parse HTML → DB Insert
  (configurable)     (with retry)    (BeautifulSoup) (pooled)
  
  Default: 1s + 30s timeout + parse time + DB time

Throughput (estimated):
  • 1 request/second (default rate limit)
  • ~5000 items/hour per scraper
  • 5 parallel scrapers = ~25000 items/hour total
  
Memory Usage:
  • HTTP Session: ~1MB
  • DB Connection Pool (10): ~5-10MB
  • Typical item in memory: <1KB
  • Total process: ~50-100MB typical

Optimization:
  • Connection pooling: Reuse DB connections
  • HTTP session persistence: Reduce overhead
  • Rate limiting: Prevent overwhelming server
  • Batch inserts: Faster DB operations
```

## 📈 Growth Path

```
Version 1.0 (Current) ─────────────────────┐
│                                          │
├─ Basic scraping for 5 data types        │
├─ Simple error handling                   │
├─ File-based logging                     │
├─ PostgreSQL integration                 │
└─ Manual execution                       │

              │
              ▼

Ideas for Future Versions:
              │
    ┌─────────┼─────────┐
    │         │         │
    ▼         ▼         ▼
Scheduled  Caching   Advanced
Execution  System    Parsing

Async     URL        Database
Scraping  Filtering  Migrations

Machine   API        Distributed
Learning  Endpoint   Scraping
(ML)                 
```

---

This provides a complete visual overview of the MentorPath Scraper architecture, data flow, and organization.

For detailed information, see the documentation files.
