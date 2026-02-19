# MentorPath - API Documentation

## Base URL

```
Development: http://localhost:5000/api
Production: [Your production URL]/api
```

## Authentication

All requests (except login/signup) require JWT token in Authorization header:

```
Authorization: Bearer <jwt_token>
```

---

## Auth Endpoints

### Register User
```
POST /auth/register
Content-Type: application/json

{
  "firstName": "string",
  "lastName": "string",
  "email": "string",
  "password": "string",
  "role": "student|mentor|admin"
}

Response: 201
{
  "success": true,
  "message": "User registered successfully",
  "data": {
    "userId": "string",
    "email": "string",
    "token": "jwt_token"
  }
}
```

### Login
```
POST /auth/login
Content-Type: application/json

{
  "email": "string",
  "password": "string"
}

Response: 200
{
  "success": true,
  "message": "Login successful",
  "data": {
    "userId": "string",
    "email": "string",
    "token": "jwt_token",
    "user": { ...user object }
  }
}
```

### Forgot Password
```
POST /auth/forgot-password
Content-Type: application/json

{
  "email": "string"
}

Response: 200
{
  "success": true,
  "message": "Password reset email sent"
}
```

### Reset Password
```
POST /auth/reset-password/:token
Content-Type: application/json

{
  "password": "string"
}

Response: 200
{
  "success": true,
  "message": "Password updated successfully"
}
```

### Logout
```
POST /auth/logout
Authorization: Bearer <token>

Response: 200
{
  "success": true,
  "message": "Logout successful"
}
```

---

## Career Discovery Endpoints

### Get All Careers
```
GET /careers?page=1&limit=10&industry=tech&search=developer
Authorization: Bearer <token>

Response: 200
{
  "success": true,
  "data": [
    {
      "careerId": "string",
      "title": "string",
      "industry": "string",
      "salaryMin": number,
      "salaryMax": number,
      "demand": "high|medium|low",
      "skills": ["string"],
      "description": "string"
    }
  ],
  "pagination": {
    "page": 1,
    "limit": 10,
    "total": 100
  }
}
```

### Get Career by ID
```
GET /careers/:careerId
Authorization: Bearer <token>

Response: 200
{
  "success": true,
  "data": { ...career object with full details }
}
```

### Search Careers
```
GET /careers/search?q=developer&industry=tech
Authorization: Bearer <token>

Response: 200
{
  "success": true,
  "data": [...careers matching search]
}
```

### Get Careers by Industry
```
GET /careers/industry/:industry
Authorization: Bearer <token>

Response: 200
{
  "success": true,
  "data": [...careers in specified industry]
}
```

---

## Roadmap Endpoints

### Get All Roadmaps
```
GET /roadmaps?page=1&limit=10&difficulty=beginner&career=tech
Authorization: Bearer <token>

Response: 200
{
  "success": true,
  "data": [
    {
      "roadmapId": "string",
      "title": "string",
      "description": "string",
      "difficulty": "beginner|intermediate|advanced",
      "duration": "6 months",
      "steps": ["string"],
      "enrolledCount": number
    }
  ],
  "pagination": { ...page info }
}
```

### Get Roadmap by ID
```
GET /roadmaps/:roadmapId
Authorization: Bearer <token>

Response: 200
{
  "success": true,
  "data": { ...roadmap with steps, courses, mentors }
}
```

### Enroll in Roadmap
```
POST /roadmaps/:roadmapId/enroll
Authorization: Bearer <token>

Response: 200
{
  "success": true,
  "message": "Enrolled successfully",
  "data": {
    "enrollmentId": "string",
    "roadmapId": "string",
    "progress": 0
  }
}
```

### Get Roadmaps by Career
```
GET /roadmaps/career/:careerTitle
Authorization: Bearer <token>

Response: 200
{
  "success": true,
  "data": [...roadmaps for specific career]
}
```

---

## Course Endpoints

### Get All Courses
```
GET /courses?page=1&limit=10&level=beginner&provider=udemy
Authorization: Bearer <token>

Response: 200
{
  "success": true,
  "data": [
    {
      "courseId": "string",
      "title": "string",
      "provider": "string",
      "level": "beginner|intermediate|advanced",
      "duration": "40 hours",
      "price": number,
      "rating": 4.5,
      "studentCount": number
    }
  ],
  "pagination": { ...page info }
}
```

### Get Course by ID
```
GET /courses/:courseId
Authorization: Bearer <token>

Response: 200
{
  "success": true,
  "data": { ...course with modules and prerequisites }
}
```

### Enroll in Course
```
POST /courses/:courseId/enroll
Authorization: Bearer <token>

Response: 201
{
  "success": true,
  "message": "Enrolled successfully",
  "data": {
    "enrollmentId": "string",
    "courseId": "string",
    "progress": 0
  }
}
```

### Rate Course
```
POST /courses/:courseId/rate
Authorization: Bearer <token>
Content-Type: application/json

{
  "rating": 1-5,
  "review": "string"
}

Response: 201
{
  "success": true,
  "message": "Rating submitted",
  "data": { ...updated course with rating }
}
```

---

## Mentor Endpoints

### Get All Mentors
```
GET /mentors?page=1&limit=10&expertise=web-dev&rating-min=4
Authorization: Bearer <token>

Response: 200
{
  "success": true,
  "data": [
    {
      "mentorId": "string",
      "name": "string",
      "expertise": ["string"],
      "rating": 4.8,
      "hourlyRate": number,
      "menteeCount": number,
      "bio": "string"
    }
  ],
  "pagination": { ...page info }
}
```

### Get Mentor by ID
```
GET /mentors/:mentorId
Authorization: Bearer <token>

Response: 200
{
  "success": true,
  "data": { ...mentor with full profile and reviews }
}
```

### Request Mentor
```
POST /mentors/:mentorId/request
Authorization: Bearer <token>
Content-Type: application/json

{
  "message": "string",
  "skillsToLearn": ["string"]
}

Response: 201
{
  "success": true,
  "message": "Request sent successfully",
  "data": {
    "requestId": "string",
    "status": "pending"
  }
}
```

### Rate Mentor
```
POST /mentors/:mentorId/rate
Authorization: Bearer <token>
Content-Type: application/json

{
  "rating": 1-5,
  "review": "string"
}

Response: 201
{
  "success": true,
  "message": "Rating submitted"
}
```

---

## Certification Endpoints

### Get All Certifications
```
GET /certifications?page=1&limit=10&provider=aws&level=associate
Authorization: Bearer <token>

Response: 200
{
  "success": true,
  "data": [
    {
      "certId": "string",
      "title": "string",
      "provider": "string",
      "level": "associate|professional|expert",
      "duration": "3 months",
      "cost": number,
      "demand": "high|medium|low"
    }
  ],
  "pagination": { ...page info }
}
```

### Get Certification by ID
```
GET /certifications/:certId
Authorization: Bearer <token>

Response: 200
{
  "success": true,
  "data": { ...certification with prerequisites and skills }
}
```

### Earn Certification
```
POST /certifications/:certId/earn
Authorization: Bearer <token>
Content-Type: application/json

{
  "achievementDate": "2024-01-15",
  "certificateUrl": "string"
}

Response: 201
{
  "success": true,
  "message": "Certification added to profile"
}
```

### Get Certifications by Provider
```
GET /certifications/provider/:providerName
Authorization: Bearer <token>

Response: 200
{
  "success": true,
  "data": [...certifications from specific provider]
}
```

---

## Search Endpoints

### Global Search
```
GET /search?q=python&type=course,mentor,career&limit=20
Authorization: Bearer <token>

Response: 200
{
  "success": true,
  "data": {
    "courses": [...],
    "mentors": [...],
    "careers": [...]
  }
}
```

### Advanced Search
```
GET /search/advanced
Query Parameters:
  - keyword: string
  - type: course|mentor|career|roadmap|certification
  - minPrice: number
  - maxPrice: number
  - minRating: number
  - difficulty: beginner|intermediate|advanced
  - page: number
  - limit: number

Authorization: Bearer <token>

Response: 200
{
  "success": true,
  "data": [...search results],
  "pagination": { ...page info }
}
```

### Get Autocomplete Suggestions
```
GET /search/autocomplete?q=web
Authorization: Bearer <token>

Response: 200
{
  "success": true,
  "data": ["Web Development", "Web Design", "Webinars", ...]
}
```

---

## Error Responses

### 400 Bad Request
```json
{
  "success": false,
  "error": "Validation error",
  "details": [
    {
      "field": "email",
      "message": "Invalid email format"
    }
  ]
}
```

### 401 Unauthorized
```json
{
  "success": false,
  "error": "Authentication required",
  "message": "Please provide valid JWT token"
}
```

### 403 Forbidden
```json
{
  "success": false,
  "error": "Access denied",
  "message": "You don't have permission to access this resource"
}
```

### 404 Not Found
```json
{
  "success": false,
  "error": "Resource not found",
  "message": "The requested resource does not exist"
}
```

### 500 Internal Server Error
```json
{
  "success": false,
  "error": "Internal server error",
  "message": "An unexpected error occurred"
}
```

---

## Rate Limiting

- **Authenticated requests**: 1000 requests per hour
- **Authentication endpoints**: 5 requests per minute (per IP)
- **Search endpoints**: 100 requests per minute

Headers returned:
```
X-RateLimit-Limit: 1000
X-RateLimit-Remaining: 999
X-RateLimit-Reset: 1640995200
```

---

## Response Format

All successful API responses follow this format:

```json
{
  "success": true,
  "data": { ...actual data },
  "message": "Optional message",
  "timestamp": "2024-01-15T10:30:00Z"
}
```

---

## Headers

**Required:**
- `Content-Type: application/json`
- `Authorization: Bearer <token>` (except for auth endpoints)

**Optional:**
- `Accept-Language: en` (for localization)
- `User-Agent: [your-app]`

---

## Versioning

API endpoints are versioned. Future versions may be accessed via:
```
/api/v2/careers
```

Current version: v1 (default)

---

## Webhooks

Implement webhooks for:
- `course.enrollment`
- `mentor.request`
- `certification.earned`
- `roadmap.completed`

Configure webhooks in dashboard settings.

---

## Testing API

### Using cURL

```bash
# Register
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "firstName": "John",
    "lastName": "Doe",
    "email": "john@example.com",
    "password": "SecurePass123!",
    "role": "student"
  }'

# Login
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "SecurePass123!"
  }'

# Get Careers (with token)
curl -X GET http://localhost:5000/api/careers \
  -H "Authorization: Bearer YOUR_JWT_TOKEN"
```

### Using Postman

1. Import the Postman collection from `/docs/mentorpath.postman_collection.json`
2. Set environment variable `BASE_URL` to `http://localhost:5000/api`
3. Set environment variable `AUTH_TOKEN` to your JWT token from login
4. Execute requests with pre-configured headers and auth

---

## Best Practices

1. **Always include authorization token** in protected endpoints
2. **Use pagination** for large result sets
3. **Implement retry logic** with exponential backoff
4. **Validate input** on client side before sending
5. **Handle rate limiting** gracefully with backoff
6. **Cache responses** where appropriate (GET requests)
7. **Use webhooks** for real-time updates instead of polling
8. **Implement request timeouts** (recommended: 30 seconds)
9. **Log all API errors** for debugging
10. **Monitor API performance** metrics regularly

---

Last Updated: 2024
Version: 1.0
