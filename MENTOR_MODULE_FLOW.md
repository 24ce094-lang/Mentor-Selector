# Mentor Module – Complete End‑to‑End Flow (Scraper → DB → Backend → Frontend)

This document explains **exactly how the Mentor module works** in this project—from **scraping** IIT faculty pages, to **filtering/validation**, to **storing in MongoDB**, to **serving via the backend API**, and finally **rendering in the frontend UI**.

It uses **`mentorpath/scraper/src/mentors/iit_bombay_scraper.py`** as the concrete end‑to‑end example.

---

## 1) High‑level architecture (Mentor module)

### The data path

1. **Scraper(s)** produce a list of mentor dictionaries (Python).
2. **Collector** runs multiple scrapers and concatenates results.
3. **Pipeline** validates and normalizes records, then **inserts/upserts** into MongoDB (`mentorpath` DB, `mentors` collection).
4. **Backend** reads mentors from MongoDB and exposes them via REST endpoints.
5. **Frontend** calls those endpoints and renders mentor cards/search results.

---

## 2) Scraping layer (Example: IIT Bombay)

### File: `mentorpath/scraper/src/mentors/iit_bombay_scraper.py`

**Responsibility**
- Download the IIT Bombay faculty page HTML (via `requests`)
- Parse it (via `BeautifulSoup`)
- Extract mentor fields
- Output a list of dicts + write a local JSON snapshot file

**Key function**
- `scrape_iit_bombay()` → returns `List[Dict]`

**Output shape (important)**
Every mentor dict must include at least:
- `name` (string)
- `institution` (string)
- `domain` (string)
And should include (for better UI):
- `designation`, `email`, `image`, `profile_url`, `expertise` (list), `source`

**Example output record (IIT Bombay)**
```json
{
  "institution": "IIT Bombay",
  "name": "Prof. ABC XYZ",
  "designation": "",
  "domain": "Computer Science and Engineering",
  "expertise": [],
  "email": "",
  "image": "https://www.iitb.ac.in/path/to/img.jpg",
  "profile_url": "https://www.iitb.ac.in/path/to/profile",
  "source": "scraped"
}
```

**Local JSON snapshot**
- Writes: `iit_bombay_faculty.json` in `mentorpath/scraper/` (current working directory when you run the script)

**Entry point**
- `run()` calls `scrape_iit_bombay()` so the orchestrator can run it.

---

## 3) Mentor collection / orchestration layer (run all scrapers)

### File: `mentorpath/scraper/src/mentors/run_mentors.py`

**Responsibility**
- Defines `MentorCollector`
- Registers all available institution scrapers (Bombay, Kanpur, Roorkee, etc.)
- Runs them one-by-one
- Aggregates all lists into one big list
- Returns combined raw records

**Where scrapers are registered**
- `MentorCollector.__init__()` → `self.scrapers = [ ... ]`

**How it runs**
- `MentorCollector.collect_from_all_sources()` loops through enabled scrapers:
  - calls the scraper function
  - extends `self.all_records`
  - records stats (success/failure, count)

**Example (IIT Bombay path)**
- Collector calls `run()` from `iit_bombay_scraper.py`
- That returns `faculty` list (raw mentor dicts)
- Collector adds those to `self.all_records`

---

## 4) Pipeline layer (filtering, validation, normalization, database insert)

### File: `mentorpath/scraper/src/pipelines/mentor_pipeline.py`

**Responsibility**
- Validates raw mentor dicts (minimum required fields)
- Normalizes fields to consistent schema
- Inserts or updates mentors into MongoDB
- Indexes mentors into OpenSearch (if configured)

### 4.1 Validation (Filtering)

**Where**
- `MentorPipeline.validate_mentor(mentor)`

**Rules (current code)**
- Required fields: `name`, `institution`, `domain`
- `expertise` must be a list (string gets converted into list)

**Effect**
- If a scraper does **not** provide `domain`, pipeline marks it invalid and skips it.

### 4.2 Normalization

**Where**
- `MentorPipeline.normalize_mentor(mentor)`

**What it does**
- Trims strings
- Normalizes `profileUrl` by mapping:
  - `profileUrl` ← `mentor.profileUrl` OR `mentor.profile_url`
- Ensures `expertise` is a clean list of non-empty strings
- Adds timestamps: `scrapedAt`, `createdAt`, `updatedAt`

**Normalized example**
```json
{
  "name": "Prof. ABC XYZ",
  "institution": "IIT Bombay",
  "domain": "Computer Science and Engineering",
  "designation": "",
  "email": "",
  "profileUrl": "https://www.iitb.ac.in/path/to/profile",
  "image": "https://www.iitb.ac.in/path/to/img.jpg",
  "expertise": [],
  "source": "scraped",
  "scrapedAt": "2026-03-18T12:34:56.789Z",
  "createdAt": "2026-03-18T12:34:56.789Z",
  "updatedAt": "2026-03-18T12:34:56.789Z",
  "isActive": true
}
```

### 4.3 Database insert / update (MongoDB)

**Where**
- `MentorPipeline.insert_mentor(normalized)`

**Collection**
- Always uses MongoDB collection: **`mentors`**

**Duplicate check**
- `MentorPipeline.check_duplicate()` currently checks:
  - by `email` (if present)
  - otherwise by `name` (note: institution is not currently used in the query in this code path)

**Upsert behavior**
- If existing mentor found: update it
- Else: insert new mentor

### 4.4 OpenSearch indexing

**Where**
- `src/pipelines/index_to_opensearch.py` via `index_to_opensearch(...)`

**Purpose**
- Enables fast search endpoint for frontend search queries.

---

## 5) Unified runner (scrape + pipeline in one command)

### File: `mentorpath/scraper/run_all_scrapers.py`

**Responsibility**
- CLI entrypoint to run scrapers + (optionally) pipeline.

**Flow**
1. Creates `MentorCollector`
2. Calls `collector.collect_from_all_sources()` → raw mentors
3. Calls `run_pipeline(raw_mentors)` (unless `--no-pipeline`)

**Command example**
```bash
cd mentorpath/scraper
python run_all_scrapers.py
```

---

## 6) Database layer

### File: `mentorpath/scraper/src/common/database.py`

**Responsibility**
- Connects Python scraper to MongoDB
- Provides `db.<collection>` access

**Defaults**
- URI: `mongodb://localhost:27017` (unless `MONGODB_URI` env var set)
- DB name: `mentorpath` (unless `MONGODB_DATABASE` set)

---

## 7) Backend API layer (Node/Express)

### File: `mentorpath/backend/src/routes/mentors.routes.js`

**Responsibility**
- Defines HTTP routes for mentors.

**Endpoints**
- `GET /api/mentors` → list mentors
- `GET /api/mentors/:id` → single mentor
- `POST /api/mentors/admin/reindex` → reindex in OpenSearch

### File: `mentorpath/backend/src/controllers/mentors/mentorController.js`

**Responsibility**
- Controller handlers called by the routes.

**Main handlers**
- `getAllMentors` → calls mentor service to fetch list
- `getMentorById` → fetch one by Mongo `_id`

### File: `mentorpath/backend/src/services/mentors/mentorService.js`

**Responsibility**
- Database access logic for mentors.

**Current behavior**
- Reads from MongoDB **`mentors`** collection (via `MentorEnhanced` model)
- Returns mentors to controller.

### File: `mentorpath/backend/src/models/MentorEnhanced.js`

**Responsibility**
- Mongoose schema for mentors stored in MongoDB collection `mentors`.

**Important fields used by UI**
- `name`, `institution`, `designation`, `domain(s)`, `expertise`, `bio`, `profile_url`, `image`

---

## 8) Frontend layer (React)

### File: `mentorpath/frontend/src/services/mentors.js`

**Responsibility**
- Axios client wrappers to call backend.

**Main calls**
- `getAllMentors()` → `GET /mentors`
- `searchMentors(q, institute, limit)` →
  - If no search: `GET /mentors`
  - Else: `GET /search/mentors` (OpenSearch-backed route)

### File: `mentorpath/frontend/src/pages/Mentors.jsx`

**Responsibility**
- Mentors listing page UI.

**What it displays**
- `mentor.name`
- `mentor.designation` + `mentor.institution`
- `mentor.domain`
- `mentor.expertise` list (if present)
- `mentor.bio` snippet (if present)
- `mentor.profileUrl` link (if present)

**Important mapping note**
- Backend/Mongo might store profile URL as `profile_url`
- Python pipeline stores as `profileUrl`
- Frontend currently checks `mentor.profileUrl` for link.  
  If you see “View Profile” missing, it usually means the stored document has `profile_url` but not `profileUrl`. The Python pipeline already maps `profile_url` → `profileUrl` during normalization.

---

## 9) Full IIT Bombay “example walk-through”

### Step A — Run the system
Command:
```bash
cd mentorpath/scraper
python run_all_scrapers.py
```

### Step B — IIT Bombay scraper runs
`MentorCollector` calls:
- `iit_bombay_scraper.run()` → `scrape_iit_bombay()`

The scraper:
1. requests IITB faculty page
2. parses HTML
3. builds list of mentor dicts
4. writes `iit_bombay_faculty.json`
5. returns list to collector

### Step C — Collector aggregates
Collector appends IITB list into `all_records`.

### Step D — Pipeline validates and stores
Pipeline:
1. validates required fields (`name`, `institution`, `domain`)
2. normalizes fields (`profileUrl`, timestamps, expertise list)
3. upserts into MongoDB collection `mentors`

### Step E — Backend serves
Frontend calls:
- `GET /api/mentors` (or search route)
Backend:
1. controller → service → MongoDB
2. returns JSON list of mentors

### Step F — Frontend renders
`Mentors.jsx` renders each mentor card using those fields.

---

## 10) Mentor-related files list (quick reference)

### Scraper (Python)
- `mentorpath/scraper/run_all_scrapers.py` — one-command runner for mentor collection + pipeline
- `mentorpath/scraper/src/mentors/run_mentors.py` — registers institution scrapers and aggregates results
- `mentorpath/scraper/src/pipelines/mentor_pipeline.py` — validate/normalize/upsert to MongoDB + index OpenSearch
- `mentorpath/scraper/src/pipelines/index_to_opensearch.py` — OpenSearch indexing helper
- `mentorpath/scraper/src/common/database.py` — MongoDB connection used by the pipeline

### Institution scrapers (Python)
- `mentorpath/scraper/src/mentors/iit_bombay_scraper.py`
- `mentorpath/scraper/src/mentors/iit_kanpur_scraper.py`
- `mentorpath/scraper/src/mentors/iit_roorkee_scraper.py`
- `mentorpath/scraper/src/mentors/iit_indore_cse_scraper.py`
- `mentorpath/scraper/src/mentors/iit_jammu_faculty_scraper.py`
- `mentorpath/scraper/src/mentors/iit_ropar_scraper.py`
- `mentorpath/scraper/src/mentors/iitbbs_faculty_scraper.py`
- `mentorpath/scraper/src/mentors/iitgn_scraper.py`
- `mentorpath/scraper/src/mentors/iitism_faculty_scraper.py`
- `mentorpath/scraper/src/mentors/iittp_cse_scraper.py`

### Backend (Node/Express)
- `mentorpath/backend/src/routes/mentors.routes.js` — mentor REST routes
- `mentorpath/backend/src/controllers/mentors/mentorController.js` — handlers
- `mentorpath/backend/src/services/mentors/mentorService.js` — DB fetch logic
- `mentorpath/backend/src/models/MentorEnhanced.js` — Mongoose schema (`mentors` collection)

### Frontend (React)
- `mentorpath/frontend/src/services/mentors.js` — API calls
- `mentorpath/frontend/src/pages/Mentors.jsx` — mentors list UI
- `mentorpath/frontend/src/pages/MentorDetail.jsx` — mentor details page (if used)

---

## 11) Common issues (what to check)

### “Scraped JSON exists but DB has nothing”
- Pipeline likely rejected records due to missing required fields (especially `domain`)
- Or MongoDB not running / wrong URI

### “Mentors show only name/institution/domain”
- Scraper isn’t extracting designation/bio/expertise/email/image
- Pipeline normalizes but cannot invent data that isn’t scraped

### “View Profile link missing”
- Stored document has `profile_url` but not `profileUrl` (or empty).  
  Pipeline maps it, but scraper must provide a usable URL.

---

## 12) OpenSearch flow (Mentor module only)

This project uses OpenSearch **only for fast mentor search**. MongoDB remains the source of truth for full mentor profiles; OpenSearch stores a **search-friendly subset** of fields plus a pointer (`mentor_id`) back to MongoDB.

### 12.1 When indexing happens (scraper → pipeline → OpenSearch)

**File:** `mentorpath/scraper/src/pipelines/mentor_pipeline.py`  
**Call site:** inside `MentorPipeline.insert_mentor(...)`

Flow:
1. Pipeline inserts/updates a mentor in MongoDB `mentors` collection.
2. Pipeline calls `index_to_opensearch(normalizedMentor, mongoObjectIdString)`.
3. If OpenSearch is unavailable or the Python package is missing, indexing is skipped (Mongo insert still succeeds).

**Indexing helper file:** `mentorpath/scraper/src/pipelines/index_to_opensearch.py`

What it does:
- Tries to import `opensearchpy`
  - If missing: sets `HAS_OPENSEARCH = False` and logs a warning (“indexing disabled”)
- Connects to OpenSearch at:
  - Host: `OPENSEARCH_HOST` (default `localhost`)
  - Port: `OPENSEARCH_PORT` (default `9200`)
  - Index: `OPENSEARCH_INDEX` (default `mentors`)
- Indexes a **search_doc** (not the full mentor record), for example:

```json
{
  "mentor_id": "65f8...mongoObjectId...",
  "name": "Prof. ABC XYZ",
  "institution": "IIT Bombay",
  "domain": "Computer Science and Engineering",
  "designation": "",
  "expertise": [],
  "bio": "",
  "image": "https://...",
  "profileUrl": "https://...",
  "isActive": true,
  "createdAt": "2026-03-18T..."
}
```

Important: it uses the **MongoDB `_id` string as the OpenSearch document id** too, so updates overwrite cleanly.

### 12.2 How search works (frontend → backend → OpenSearch → MongoDB)

#### Frontend entrypoint
**File:** `mentorpath/frontend/src/services/mentors.js`

When a user enters a search query or selects an institute:
- Frontend calls: `GET /api/search/mentors?q=<query>&institute=<Institute>&limit=<n>`

#### Backend route
**File:** `mentorpath/backend/src/routes/mentorSearch.routes.js`

Endpoint:
- `GET /api/search/mentors`

It forwards params to:
- `mentorSearchService.searchMentors({ q, institute, limit })`

#### Backend OpenSearch query + MongoDB “rehydration”
**File:** `mentorpath/backend/src/services/search/mentorSearch.service.js`

Steps:
1. Build an OpenSearch query:
   - Uses `multi_match` over: `name^3`, `expertise^2`, `domain`, `bio`, `designation`
   - Adds a `match` filter for `institution` if institute is provided
   - If no query terms: uses `match_all`
2. Send query to OpenSearch index (default `mentors`)
3. Read hits and extract `mentor_id` from `_source` (this is the MongoDB `_id`)
4. Fetch full mentor documents from MongoDB using those IDs
5. Return the full mentor profiles back to the frontend in ranked order

Fallback behavior:
- If OpenSearch errors, the backend falls back to a MongoDB regex-based search using `MentorEnhanced`.

### 12.3 OpenSearch index creation / mappings (setup)

There are two index-setup paths in this project:

1) **Backend “ensureIndex” auto-creation**
- **File:** `mentorpath/backend/src/services/search/opensearchSync.service.js`
- On first indexing, it checks if the index exists; if not, it creates it with basic mappings for:
  - `name`, `institution`, `bio`, `expertise`

2) **Search-engine initialization script**
- **File:** `mentorpath/search-engine/init_indices.py`
- Purpose: create indices from JSON mapping files (or create a fallback `mentors` index)
- Typically used when you bring up OpenSearch for the first time.

### 12.4 Files involved (OpenSearch – Mentor module)

**Scraper side (Python)**
- `mentorpath/scraper/src/pipelines/index_to_opensearch.py` — indexes mentor search docs to OpenSearch
- `mentorpath/scraper/src/pipelines/mentor_pipeline.py` — calls indexing after MongoDB upsert

**Backend side (Node)**
- `mentorpath/backend/src/routes/mentorSearch.routes.js` — `/api/search/mentors` route
- `mentorpath/backend/src/services/search/mentorSearch.service.js` — OpenSearch query + MongoDB rehydration
- `mentorpath/backend/src/services/search/opensearchSync.service.js` — index creation + indexing helpers + reindex

**Search-engine utilities**
- `mentorpath/search-engine/init_indices.py` — optional index creation utility

