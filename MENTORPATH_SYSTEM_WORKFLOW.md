# MentorPath System Workflow: IIT Bombay Scraper to Frontend Display

## Complete System Architecture Overview

This document explains the complete workflow of how IIT Bombay faculty data flows from web scraping through the entire system to frontend display. Each component and file is explained in detail with data flow.

## 1. DATA SCRAPING LAYER

### File: `scraper/src/mentors/iit_bombay_scraper.py`
**Purpose**: Scrapes faculty data from IIT Bombay's website
**Location**: `c:\Projects\SGP-Final\mentorpath\scraper\src\mentors\iit_bombay_scraper.py`

**What it does**:
- Makes HTTP requests to `https://www.iitb.ac.in/en/people`
- Uses BeautifulSoup to parse HTML content
- Extracts faculty information from HTML elements with CSS selectors like `.faculty`, `.people`, `.person`, `.team-member`, `article`
- For each faculty member found, extracts:
  - Name (first line of text content)
  - Profile URL (from `<a>` tags)
  - Image URL (from `<img>` tags)
- Creates structured data with fields:
  ```json
  {
    "institution": "IIT Bombay",
    "name": "Faculty Name",
    "designation": "",
    "email": "",
    "image": "https://...",
    "profile_url": "https://...",
    "source": "scraped"
  }
  ```
- Saves data to `iit_bombay_faculty.json` file
- Returns the faculty list for further processing

**Data Output**: JSON file `iit_bombay_faculty.json` with array of faculty objects

---

## 2. SCRAPER ORCHESTRATION LAYER

### File: `scraper/src/mentors/run_mentors.py`
**Purpose**: Orchestrates multiple institution scrapers
**Location**: `c:\Projects\SGP-Final\mentorpath\scraper\src\mentors\run_mentors.py`

**What it does**:
- Defines `MentorCollector` class that manages multiple scrapers
- Contains configuration for each scraper:
  ```python
  {
    "name": "IIT Bombay",
    "scraper": run_iitb_scraper,  # Function reference
    "enabled": True
  }
  ```
- Calls `scrape_iit_bombay()` function from `iit_bombay_scraper.py`
- Collects results from all enabled scrapers
- Maintains statistics: total records, successful/failed scrapers
- Returns combined data from all institutions

**Data Flow**: Takes output from `iit_bombay_scraper.py` and combines with other institution data

---

## 3. DATA PROCESSING & NORMALIZATION LAYER

### File: `scraper/src/pipeline/mentor_pipeline.py`
**Purpose**: Processes scraped data and stores in databases
**Location**: `c:\Projects\SGP-Final\mentorpath\scraper\src\pipeline\mentor_pipeline.py`

**What it does**:
- Reads JSON files like `iit_bombay_faculty.json`
- For each faculty member, applies data normalization using `Normalizer` class:
  - `normalize_name()`: Cleans and formats names
  - `normalize_email()`: Validates and lowercases emails
  - `normalize_url()`: Resolves relative URLs to absolute
  - `normalize_text()`: Cleans whitespace and formatting

### File: `scraper/src/common/normalizer.py`
**Purpose**: Standardizes data formats
**Location**: `c:\Projects\SGP-Final\mentorpath\scraper\src\common\normalizer.py`

**Normalization Rules**:
- Names: `"  John   Doe  "` → `"John Doe"`
- Emails: `"JOHN@EXAMPLE.COM"` → `"john@example.com"`
- URLs: Relative paths converted to absolute URLs
- Text: Multiple spaces collapsed to single spaces

### File: `scraper/src/common/validator.py`
**Purpose**: Validates data quality before storage
**Location**: `c:\Projects\SGP-Final\mentorpath\scraper\src\common\validator.py`

**Validation Rules**:
- Must have a name field
- Email must contain '@' if present
- Returns `(is_valid, errors_list)` tuple

**Data Flow**: Raw scraped data → Normalized data → Validated data

---

## 4. DATABASE STORAGE LAYER

### MongoDB Storage Process
**Database**: `mentorpath` (configured in environment)
**Collection**: `mentors`

**What happens**:
- Connects to MongoDB using `MongoClient(MONGO_URL)`
- For each validated mentor, performs upsert operation:
  ```javascript
  // Query by profile_url if available, otherwise by name+institution
  query = {"profile_url": mentor["profile_url"]} || {"name": mentor["name"], "institution": mentor["institution"]}
  UpdateOne(query, {"$set": mentor_data}, {upsert: true})
  ```
- Uses bulk write operations for efficiency
- Adds `createdAt` timestamp for new documents

**Data Schema** (from `MentorEnhanced.js`):
```javascript
{
  institution: String,     // "IIT Bombay"
  name: String,           // "Dr. John Doe"
  title: String,
  designation: String,    // "Professor"
  email: String,          // "john.doe@iitb.ac.in"
  profile_url: String,    // "https://www.iitb.ac.in/en/..."
  image: String,          // "https://www.iitb.ac.in/..."
  bio: String,
  domains: [String],      // ["Computer Science", "AI"]
  expertise: [String],    // ["Machine Learning", "Data Science"]
  experience_years: Number,
  rating: Number,         // Default: 0
  source: String,         // "scraped"
  createdAt: Date,
  updatedAt: Date
}
```

---

## 5. SEARCH INDEXING LAYER

### OpenSearch Indexing Process
**Search Engine**: OpenSearch (Elasticsearch-compatible)
**Index**: `mentors` (configured in environment)

**What happens**:
- After MongoDB storage, data is indexed in OpenSearch
- Document ID generated from: `profile_url` or `name-institution` slug
- Full mentor document indexed for search
- Enables fast text search across name, bio, expertise, domains

**Index Structure**:
```json
{
  "_id": "https://www.iitb.ac.in/en/people/john-doe",
  "institution": "IIT Bombay",
  "name": "Dr. John Doe",
  "designation": "Professor",
  "email": "john.doe@iitb.ac.in",
  "expertise": ["Machine Learning", "AI"],
  "bio": "Expert in computer science...",
  "mentor_id": "ObjectId from MongoDB"
}
```

---

## 6. BACKEND API LAYER

### File: `backend/src/routes/mentors.routes.js`
**Purpose**: Defines mentor-related API endpoints
**Location**: `c:\Projects\SGP-Final\mentorpath\backend\src\routes\mentors.routes.js`

**API Endpoints**:
- `GET /api/mentors` - Get all mentors (with pagination)
- `GET /api/mentors/:id` - Get specific mentor by ID
- `POST /api/mentors/admin/reindex` - Reindex mentors in search

### File: `backend/src/controllers/mentors/mentorController.js`
**Purpose**: Handles mentor API requests
**Location**: `c:\Projects\SGP-Final\mentorpath\backend\src\controllers\mentors\mentorController.js`

**Controller Functions**:
- `getAllMentors()`: Calls `mentorService.getMentors()` with limit 200
- `getMentorById()`: Fetches single mentor by MongoDB ObjectId
- `reindexMentors()`: Triggers reindexing of all mentors

### File: `backend/src/services/mentors/mentorService.js`
**Purpose**: Business logic for mentor operations
**Location**: `c:\Projects\SGP-Final\mentorpath\backend\src\services\mentors\mentorService.js`

**Service Functions**:
- `getMentors(query, options)`: Queries MongoDB with filters and pagination
- `getMentorById(id)`: Fetches mentor by ID from MongoDB
- `upsertMentor(data)`: Updates or inserts mentor data

**Data Flow**: API Request → Controller → Service → MongoDB Query → Response

---

## 7. SEARCH API LAYER

### File: `backend/src/routes/mentorSearch.routes.js`
**Purpose**: Handles search requests using OpenSearch
**Location**: `c:\Projects\SGP-Final\mentorpath\backend\src\routes\mentorSearch.routes.js`

**API Endpoint**:
- `GET /api/search/mentors?q=search_term&institute=IIT+Bombay&limit=20`

### File: `backend/src/services/search/mentorSearch.service.js`
**Purpose**: Performs search using OpenSearch + MongoDB
**Location**: `c:\Projects\SGP-Final\mentorpath\backend\src\services\search\mentorSearch.service.js`

**Search Process**:
1. **Build OpenSearch Query**:
   ```json
   {
     "bool": {
       "must": [
         {
           "multi_match": {
             "query": "machine learning",
             "fields": ["name^3", "expertise^2", "domain", "bio", "designation"],
             "fuzziness": "AUTO"
           }
         },
         {
           "match": {
             "institution": "IIT Bombay"
           }
         }
       ]
     }
   }
   ```

2. **Execute OpenSearch Query**: Gets mentor IDs and relevance scores

3. **Fetch Full Documents**: Uses MongoDB ObjectIds to get complete mentor data

4. **Return Results**: Full mentor objects with search ranking

**Data Flow**: Search Query → OpenSearch → MongoDB IDs → Full Documents → API Response

---

## 8. FRONTEND SERVICE LAYER

### File: `frontend/src/services/mentors.js`
**Purpose**: Frontend API client for mentor operations
**Location**: `c:\Projects\SGP-Final\mentorpath\frontend\src\services\mentors.js`

**Service Functions**:
- `getAllMentors(filters)`: GET `/api/mentors`
- `searchMentors(q, institute, limit)`: GET `/api/search/mentors`
- `getMentorById(id)`: GET `/api/mentors/{id}`

**Smart Routing Logic**:
```javascript
if (!q && !institute) {
  // No search terms - use MongoDB direct query
  return api.get('/mentors', { params: { limit } });
} else {
  // Has search terms - use OpenSearch-backed search
  return api.get('/search/mentors', { params: { q, institute, limit } });
}
```

### File: `frontend/src/services/api.js`
**Purpose**: Axios configuration with authentication
**Location**: `c:\Projects\SGP-Final\mentorpath\frontend\src\services\api.js`

**Configuration**:
- Base URL: `http://localhost:5000/api` (from VITE_API_BASE_URL)
- Automatic JWT token attachment in request headers
- CORS handling for cross-origin requests

---

## 9. FRONTEND DISPLAY LAYER

### File: `frontend/src/pages/Mentors.jsx`
**Purpose**: Main mentors listing page
**Location**: `c:\Projects\SGP-Final\mentorpath\frontend\src\pages\Mentors.jsx`

**Features**:
- Search input for mentor names/skills/bio
- Institute filter dropdown (IIT Bombay, IIT Delhi, etc.)
- Real-time search as user types
- Loading states and error handling
- Displays mentor cards with:
  - Name and designation
  - Institution
  - Profile image
  - Expertise areas

**Data Flow**:
1. User types search query → `setSearchQuery()`
2. `useEffect` triggers → `fetchMentors()`
3. Calls `mentorService.searchMentors(query, institute)`
4. API request to backend
5. Backend queries OpenSearch/MongoDB
6. Results displayed in mentor cards

---

## COMPLETE DATA FLOW SUMMARY

### IIT Bombay Faculty Data Journey:

1. **Scraping** (`iit_bombay_scraper.py`):
   - Raw HTML → Structured JSON data

2. **Orchestration** (`run_mentors.py`):
   - Individual scraper → Combined dataset

3. **Processing** (`mentor_pipeline.py` + normalizer/validator):
   - Raw data → Clean, validated data

4. **Storage** (MongoDB):
   - Processed data → Persistent storage in `mentors` collection

5. **Indexing** (OpenSearch):
   - MongoDB data → Searchable index for fast queries

6. **API Serving** (Backend routes/controllers/services):
   - Database queries → JSON API responses

7. **Frontend Consumption** (Services + Pages):
   - API responses → User interface display

### Key Data Transformations:

**Input (from IIT Bombay website)**:
```json
{
  "institution": "IIT Bombay",
  "name": "Dr. John Doe",
  "profile_url": "https://www.iitb.ac.in/en/people/john-doe",
  "image": "/images/faculty/john-doe.jpg"
}
```

**After Normalization**:
```json
{
  "institution": "IIT Bombay",
  "name": "Dr. John Doe",
  "profile_url": "https://www.iitb.ac.in/en/people/john-doe",
  "image": "https://www.iitb.ac.in/images/faculty/john-doe.jpg",
  "source": "scraped",
  "createdAt": 1640995200
}
```

**Frontend Display**:
- Name: "Dr. John Doe"
- Institution: "IIT Bombay"
- Image: Profile picture
- Link: Profile URL
- Searchable by name, expertise, bio

### System Architecture Benefits:

1. **Separation of Concerns**: Each layer has specific responsibility
2. **Scalability**: OpenSearch handles search, MongoDB handles storage
3. **Data Quality**: Normalization and validation ensure clean data
4. **Performance**: Search queries are fast via OpenSearch
5. **Maintainability**: Modular design allows easy updates
6. **User Experience**: Real-time search and filtering

This complete workflow ensures that IIT Bombay faculty data (and data from other institutions) flows seamlessly from web scraping through to user-facing search and display functionality.</content>
<parameter name="filePath">c:\Projects\SGP-Final\MENTORPATH_SYSTEM_WORKFLOW.md