# MentorPath - Development Guidelines

## Overview

This document outlines the standards and best practices for developing the MentorPath MERN stack application.

---

## Table of Contents

1. [Project Structure](#project-structure)
2. [Code Style & Standards](#code-style--standards)
3. [Git Workflow](#git-workflow)
4. [Backend Development](#backend-development)
5. [Frontend Development](#frontend-development)
6. [Database Design](#database-design)
7. [API Development](#api-development)
8. [Testing](#testing)
9. [Performance Guidelines](#performance-guidelines)
10. [Security Guidelines](#security-guidelines)
11. [Deployment](#deployment)

---

## Project Structure

### Backend Structure

```
backend/
├── src/
│   ├── config/           # Configuration files
│   ├── controllers/      # Route handlers (MVC layer)
│   ├── middlewares/      # Express middlewares
│   ├── models/          # Database schemas
│   ├── routes/          # API route definitions
│   ├── services/        # Business logic
│   ├── utils/           # Helper functions
│   ├── validators/      # Input validation schemas
│   └── app.js
├── server.js            # Entry point
├── package.json
└── .env
```

### Frontend Structure

```
frontend/
├── src/
│   ├── components/      # React components
│   ├── pages/          # Page components
│   ├── services/       # API clients
│   ├── hooks/          # Custom React hooks
│   ├── store/          # Redux store
│   ├── styles/         # CSS files
│   ├── utils/          # Helper functions
│   ├── App.jsx
│   └── main.jsx
├── public/
├── vite.config.js
└── package.json
```

---

## Code Style & Standards

### Naming Conventions

**Files:**
- `Components`: PascalCase (e.g., `UserCard.jsx`, `LoginForm.jsx`)
- `Utilities`: camelCase (e.g., `helpers.js`, `validators.js`)
- `CSS`: kebab-case (e.g., `auth.css`, `course-card.css`)

**Variables & Functions:**
- camelCase for variables: `const userName = 'John'`
- camelCase for functions: `function getUserData() {}`
- UPPER_SNAKE_CASE for constants: `const MAX_UPLOAD_SIZE = 5242880`

**Classes & Constructors:**
- PascalCase: `class UserModel {}`, `function CreateUser() {}`

### Code Formatting

**JavaScript/JSX:**
- 2-space indentation
- Maximum line length: 100 characters
- Use semicolons
- Use single quotes for strings
- Use template literals for dynamic strings

```javascript
// Good
const greeting = 'Hello';
const message = `Welcome, ${userName}!`;
const fetchData = async () => {
  const response = await api.get('/data');
  return response.data;
};

// Avoid
const greeting = "Hello"
const message = "Welcome, " + userName + "!"
const fetchData = async () => { return api.get('/data').then(res => res.data); }
```

**CSS:**
- 2-space indentation
- Use CSS variables from variables.css
- Avoid inline styles
- Use BEM naming for complex components

```css
/* Good */
.button-primary {
  background-color: var(--primary-color);
  padding: 12px 24px;
}

/* Avoid */
<button style="background-color: #2563eb; padding: 12px 24px;"></button>
```

### Comments

- Use comments to explain "why", not "what"
- Keep comments up-to-date with code changes
- Avoid commented-out code blocks

```javascript
// Good
// Debounce search to reduce API calls
const debouncedSearch = debounce(search, 500);

// Avoid
// const oldFetchData = async () => { ... }
// function test() { ... }
```

---

## Git Workflow

### Branch Naming

```
feature/feature-name                # New features
fix/issue-description              # Bug fixes
chore/maintenance-task             # Maintenance tasks
docs/documentation-update          # Documentation
refactor/component-name            # Code refactoring
```

### Commit Messages

```
// Format
<type>: <subject>
<blank line>
<body>

// Types: feat, fix, docs, style, refactor, test, chore, perf

// Examples
feat: add course enrollment functionality
fix: resolve CORS issue in authentication middleware
docs: update API documentation for search endpoints
refactor: simplify user state management in Redux
```

### Pull Requests

1. Create feature branch from `develop`
2. Make commits with clear messages
3. Push branch and create PR
4. Request code review (minimum 2 approvals)
5. Merge to `develop` after approval
6. Tag release version on `main` branch

---

## Backend Development

### Controllers

Controllers should be thin and delegate to services.

```javascript
// src/controllers/courses/courseController.js
const { getAllCourses, getCourseById } = require('../../services/courses/courseService');

exports.getAllCourses = asyncHandler(async (req, res) => {
  const { page = 1, limit = 10, level } = req.query;
  
  const courses = await getAllCourses({ page, limit, level });
  
  res.json({
    success: true,
    data: courses,
    pagination: {
      page,
      limit,
      total: courses.length
    }
  });
});

exports.getCourseById = asyncHandler(async (req, res) => {
  const course = await getCourseById(req.params.courseId);
  
  if (!course) {
    return res.status(404).json({
      success: false,
      error: 'Course not found'
    });
  }
  
  res.json({ success: true, data: course });
});
```

### Services

Services contain business logic and interact with models.

```javascript
// src/services/courses/courseService.js
const Course = require('../../models/Course');

exports.getAllCourses = async ({ page = 1, limit = 10, level }) => {
  const skip = (page - 1) * limit;
  const query = level ? { level } : {};
  
  return await Course.find(query)
    .limit(limit)
    .skip(skip)
    .lean();
};

exports.getCourseById = async (courseId) => {
  return await Course.findById(courseId)
    .populate('modules')
    .lean();
};

exports.enrollUserInCourse = async (userId, courseId) => {
  const course = await Course.findByIdAndUpdate(
    courseId,
    { $addToSet: { enrolledUsers: userId } },
    { new: true }
  );
  
  return course;
};
```

### Models

Use Mongoose schemas with proper indexing and validation.

```javascript
// src/models/Course.js
const courseSchema = new Schema(
  {
    title: {
      type: String,
      required: [true, 'Course title is required'],
      trim: true,
      maxlength: [100, 'Title cannot exceed 100 characters']
    },
    description: {
      type: String,
      required: true
    },
    provider: {
      type: String,
      enum: ['udemy', 'coursera', 'edx'],
      required: true
    },
    level: {
      type: String,
      enum: ['beginner', 'intermediate', 'advanced'],
      default: 'beginner'
    },
    price: {
      type: Number,
      min: [0, 'Price cannot be negative']
    },
    rating: {
      type: Number,
      min: 0,
      max: 5,
      default: 0
    },
    enrolledUsers: [{ type: Schema.Types.ObjectId, ref: 'User' }]
  },
  { timestamps: true }
);

// Add indexes for frequently queried fields
courseSchema.index({ provider: 1, level: 1 });
courseSchema.index({ title: 'text', description: 'text' });
```

---

## Frontend Development

### Component Architecture

```javascript
// src/components/courses/CourseCard.jsx
import { useState } from 'react';
import { useDispatch } from 'react-redux';
import { enrollCourse } from '../../services/courses';
import '../../styles/components/course-card.css';

export default function CourseCard({ course, onEnroll }) {
  const [loading, setLoading] = useState(false);
  const dispatch = useDispatch();

  const handleEnroll = async () => {
    setLoading(true);
    try {
      await enrollCourse(course._id);
      onEnroll?.(course._id);
    } catch (error) {
      console.error('Enrollment failed:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="course-card">
      <img src={course.image} alt={course.title} className="card-image" />
      <div className="card-content">
        <h3>{course.title}</h3>
        <p className="provider">{course.provider}</p>
        <div className="card-footer">
          <span>${course.price}</span>
          <button
            onClick={handleEnroll}
            disabled={loading}
            className="btn btn-primary"
          >
            {loading ? 'Enrolling...' : 'Enroll'}
          </button>
        </div>
      </div>
    </div>
  );
}
```

### Redux Store Management

```javascript
// src/store/slices/courseSlice.js
import { createSlice } from '@reduxjs/toolkit';

const courseSlice = createSlice({
  name: 'course',
  initialState: {
    courses: [],
    selectedCourse: null,
    loading: false,
    error: null,
    filters: {
      level: null,
      provider: null,
      page: 1,
      limit: 10
    }
  },
  reducers: {
    fetchStart: (state) => {
      state.loading = true;
      state.error = null;
    },
    fetchSuccess: (state, action) => {
      state.loading = false;
      state.courses = action.payload.courses;
      state.filters = action.payload.filters;
    },
    fetchFailure: (state, action) => {
      state.loading = false;
      state.error = action.payload;
    },
    selectCourse: (state, action) => {
      state.selectedCourse = action.payload;
    },
    setFilters: (state, action) => {
      state.filters = { ...state.filters, ...action.payload };
    }
  }
});

export const {
  fetchStart,
  fetchSuccess,
  fetchFailure,
  selectCourse,
  setFilters
} = courseSlice.actions;

export default courseSlice.reducer;
```

### Custom Hooks

```javascript
// src/hooks/useFetch.js
import { useState, useEffect } from 'react';

export default function useFetch(url, options = {}) {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    let isMounted = true;

    const fetchData = async () => {
      try {
        setLoading(true);
        const response = await fetch(url, options);
        
        if (!response.ok) {
          throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const json = await response.json();
        
        if (isMounted) {
          setData(json);
          setError(null);
        }
      } catch (error) {
        if (isMounted) {
          setError(error.message);
        }
      } finally {
        if (isMounted) {
          setLoading(false);
        }
      }
    };

    fetchData();

    return () => {
      isMounted = false;
    };
  }, [url, options]);

  return { data, loading, error };
}
```

---

## Database Design

### Schema Relationships

Use MongoDB references for related data:

```javascript
// One-to-Many: User has many Courses
const userSchema = new Schema({
  enrolledCourses: [{ type: Schema.Types.ObjectId, ref: 'Course' }]
});

// Many-to-Many: Courses and Mentors
const courseSchema = new Schema({
  mentors: [{ type: Schema.Types.ObjectId, ref: 'Mentor' }]
});
```

### Indexing Strategy

```javascript
// Index frequently searched fields
schema.index({ email: 1 }, { unique: true });
schema.index({ createdAt: -1 });

// Text index for search
schema.index({ title: 'text', description: 'text' });

// Compound index
schema.index({ userId: 1, courseId: 1 });
```

---

## API Development

### Request/Response Pattern

```javascript
// Consistent response format
{
  "success": true,
  "data": { ...data },
  "message": "Operation successful",
  "timestamp": "2024-01-15T10:30:00Z"
}
```

### Error Handling

```javascript
// src/middlewares/errorHandler.js
const errorHandler = (err, req, res, next) => {
  const status = err.status || 500;
  const message = err.message || 'Internal Server Error';

  res.status(status).json({
    success: false,
    error: message,
    timestamp: new Date().toISOString()
  });
};

// Use in routes
app.use(errorHandler);
```

---

## Testing

### Backend Testing (Jest + Supertest)

```javascript
// __tests__/courses.test.js
const request = require('supertest');
const app = require('../src/app');

describe('Course Endpoints', () => {
  describe('GET /api/courses', () => {
    it('should return all courses', async () => {
      const response = await request(app)
        .get('/api/courses')
        .set('Authorization', `Bearer ${token}`);

      expect(response.status).toBe(200);
      expect(response.body.success).toBe(true);
      expect(Array.isArray(response.body.data)).toBe(true);
    });
  });
});
```

### Frontend Testing (React Testing Library)

```javascript
// src/components/__tests__/CourseCard.test.jsx
import { render, screen } from '@testing-library/react';
import CourseCard from '../CourseCard';

describe('CourseCard', () => {
  it('renders course information', () => {
    const course = {
      _id: '1',
      title: 'Web Development',
      provider: 'Udemy',
      price: 99
    };

    render(<CourseCard course={course} />);
    
    expect(screen.getByText('Web Development')).toBeInTheDocument();
    expect(screen.getByText('Udemy')).toBeInTheDocument();
  });
});
```

---

## Performance Guidelines

### Backend

- Use database indexes for frequently queried fields
- Implement pagination for large datasets
- Use lean() for read-only queries
- Cache frequently accessed data (Redis)
- Implement request rate limiting
- Use CDN for static files

### Frontend

- Code split with React.lazy() and Suspense
- Memoize components with React.memo()
- Use useCallback for function dependencies
- Optimize images with appropriate formats
- Lazy load images
- Minify and compress assets

```javascript
// Code splitting example
const CoursePage = lazy(() => import('./pages/Courses'));

<Suspense fallback={<LoadingSpinner />}>
  <CoursePage />
</Suspense>
```

---

## Security Guidelines

### Authentication & Authorization

- Use JWT with secure expiration
- Hash passwords with bcrypt (salt rounds: 10)
- Implement refresh tokens
- Use HTTPS in production
- Set secure cookies

### Input Validation

```javascript
// Always validate user input
const { body, validationResult } = require('express-validator');

router.post('/courses/enroll',
  body('courseId').isMongoId().withMessage('Invalid course ID'),
  (req, res) => {
    const errors = validationResult(req);
    if (!errors.isEmpty()) {
      return res.status(400).json({ errors: errors.array() });
    }
    // Process request
  }
);
```

### SQL Injection Prevention (N/A for MongoDB)

- Use Mongoose queries (automatic protection)
- Never concatenate user input into queries

### CORS & CSRF

```javascript
// Enable CORS securely
const cors = require('cors');
app.use(cors({
  origin: process.env.CLIENT_URL,
  credentials: true
}));
```

---

## Deployment

### Environment Variables

Create `.env` file with:

```env
# Backend
MONGODB_URI=mongodb://localhost:27017/mentorpath
PORT=5000
JWT_SECRET=your-secure-secret-key
JWT_EXPIRE=7d
NODE_ENV=production

# Frontend
VITE_API_URL=https://api.mentorpath.com
```

### Production Build

**Backend:**
```bash
npm run build  # If using TypeScript
npm start      # Run production server
```

**Frontend:**
```bash
npm run build  # Creates dist/ folder
# Deploy dist/ to CDN or static hosting
```

### Monitoring & Logging

```javascript
// Use Winston for logging
const logger = require('./utils/logger');

logger.info('Server started on port 5000');
logger.error('Database connection failed:', error);
```

---

## Tools & Dependencies

### Recommended VSCode Extensions

- ESLint
- Prettier
- Thunder Client (API testing)
- MongoDB for VS Code
- GitLens

### Development Scripts

```bash
# Backend
npm run dev           # Development server with nodemon
npm test             # Run tests
npm run lint         # ESLint check
npm run build        # Production build

# Frontend
npm run dev          # Vite dev server
npm run build        # Production build
npm run preview      # Preview production build
npm run lint         # ESLint check
```

---

## Checklist Before Deployment

- [ ] All tests passing
- [ ] ESLint without errors
- [ ] Environment variables configured
- [ ] Database connections verified
- [ ] CORS properly configured
- [ ] Rate limiting enabled
- [ ] Error handling in place
- [ ] Logging configured
- [ ] Security headers set (Helmet)
- [ ] Input validation implemented
- [ ] Password hashing with bcrypt
- [ ] JWT tokens secure
- [ ] API documentation updated
- [ ] README.md up-to-date
- [ ] Performance optimized
- [ ] Backup strategy in place

---

## Resources

- [Node.js Best Practices](https://github.com/goldbergyoni/nodebestpractices)
- [React Documentation](https://react.dev)
- [MongoDB Documentation](https://docs.mongodb.com)
- [Express.js Guide](https://expressjs.com)
- [Redux Documentation](https://redux.js.org)

---

Last Updated: 2024
Version: 1.0
