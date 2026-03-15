# MentorPath - README

## Quick Start 🚀

1. **Start all services**:
   ```bash
   # Windows
   .\run_all.bat
   ```

2. **Access the application**:
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:5000

3. **Test the app**:
   - Visit http://localhost:5173
   - Click "Find Mentors" to browse scraped mentor data
   - Use search to find mentors by expertise or institution

## Overview

**MentorPath** is a comprehensive MERN stack application designed to connect students with mentors, provide personalized learning roadmaps, and facilitate career discovery in the tech industry. The platform integrates career guidance, course recommendations, mentorship connections, and certifications tracking.

**Live Demo:** [Coming Soon]  
**Documentation:** See [API_DOCUMENTATION.md](./API_DOCUMENTATION.md) and [DEVELOPMENT_GUIDELINES.md](./DEVELOPMENT_GUIDELINES.md)

---

## Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Configuration](#configuration)
- [API Endpoints](#api-endpoints)
- [Database](#database)
- [Contributing](#contributing)
- [License](#license)
- [Support](#support)

---

## Features

### 🎓 Core Features

- **Career Discovery**: Explore career paths with salary ranges, skill requirements, and demand insights
- **Learning Roadmaps**: Personalized learning roadmaps tailored to career goals
- **Course Recommendations**: Discover and enroll in courses from top providers (Udemy, Coursera, EdX)
- **Mentorship Program**: Connect with experienced mentors for guidance and support
- **Certifications Tracking**: Track earned certifications and market demand insights
- **Advanced Search**: Global search with filters across all content types
- **User Dashboard**: Personalized dashboard with progress tracking and recommendations

### 👥 User Roles

- **Students**: Access learning resources, mentorship, and career guidance
- **Mentors**: Create profiles, offer guidance, and connect with mentees
- **Admins**: Manage content, users, and platform settings

### 🔐 Security Features

- JWT-based authentication
- Password hashing with bcrypt
- Role-based access control (RBAC)
- Rate limiting and CORS protection
- Helmet security headers

---

## Tech Stack

### Backend
- **Runtime**: Node.js
- **Framework**: Express.js 4.18
- **Database**: MongoDB with Mongoose ODM
- **Authentication**: JWT (jsonwebtoken)
- **Validation**: express-validator
- **Utilities**: bcryptjs, dotenv, cors, morgan
- **Testing**: Jest, Supertest
- **Code Quality**: ESLint

### Frontend
- **Framework**: React 18
- **Build Tool**: Vite
- **State Management**: Redux with Redux Toolkit
- **HTTP Client**: Axios
- **Routing**: React Router v6
- **Styling**: Pure CSS3 (No frameworks)
- **Icons**: React Icons
- **Testing**: React Testing Library

### Search Engine
- **Service**: OpenSearch
- **Deployment**: Docker & Docker Compose
- **Visualization**: OpenSearch Dashboards

### Scraper
- **Language**: Python 3.9+
- **Scraping**: BeautifulSoup, Selenium, Scrapy
- **Database**: PyMongo
- **Testing**: pytest

---

## Project Structure

```
mentorpath/
├── backend/                    # Node.js/Express backend
│   ├── src/
│   │   ├── config/           # Database & environment config
│   │   ├── controllers/      # Route handlers (7 modules)
│   │   ├── middlewares/      # Auth, error handling, validation
│   │   ├── models/           # Mongoose schemas (6 models)
│   │   ├── routes/           # API routes
│   │   ├── services/         # Business logic (7 services)
│   │   ├── utils/            # Helper functions
│   │   ├── validators/       # Input validation (7 modules)
│   │   └── app.js
│   ├── server.js
│   ├── package.json
│   ├── .env
│   └── .gitignore
│
├── frontend/                  # React frontend with Vite
│   ├── src/
│   │   ├── components/      # React components
│   │   │   ├── auth/       # Authentication components
│   │   │   ├── careerDiscovery/  # Career components
│   │   │   ├── roadmaps/   # Roadmap components
│   │   │   ├── courses/    # Course components
│   │   │   ├── mentors/    # Mentor components
│   │   │   ├── certifications/   # Certification components
│   │   │   ├── search/     # Search components
│   │   │   └── common/     # Shared components
│   │   ├── pages/          # Page components (11 pages)
│   │   ├── services/       # API clients (7 services)
│   │   ├── hooks/          # Custom React hooks (3 hooks)
│   │   ├── store/          # Redux store (8 slices)
│   │   ├── styles/         # CSS files (19+ stylesheets)
│   │   ├── utils/          # Utilities & helpers
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── public/
│   ├── vite.config.js
│   ├── .env
│   └── package.json
│
├── scraper/                  # Python web scraper
│   ├── src/
│   │   ├── collectors/     # Data collection modules
│   │   ├── parsers/        # Data parsing
│   │   ├── pipelines/      # Processing pipelines
│   │   └── utils/          # Utilities
│   ├── config.py
│   ├── requirements.txt
│   ├── venv/               # Virtual environment
│   └── .gitignore
│
├── search-engine/           # OpenSearch service
│   ├── docker/
│   │   └── docker-compose.yml
│   ├── config/
│   │   └── index-settings.json
│   ├── mappings/
│   │   ├── careers-mapping.json
│   │   └── courses-mapping.json
│   ├── scripts/
│   │   ├── init-indices.sh
│   │   └── health-check.sh
│   └── indexes/
│
├── PROJECT_STRUCTURE.txt     # Detailed structure overview
├── SETUP.txt                # Installation & setup guide
├── API_DOCUMENTATION.md     # Complete API reference
├── DEVELOPMENT_GUIDELINES.md # Coding standards & practices
├── README.md                # This file
└── .gitignore

```

---

## Prerequisites

### Required Software

- **Node.js**: v16.0.0 or higher
- **npm**: v7.0.0 or higher
- **MongoDB**: v4.4 or higher (local or MongoDB Atlas)
- **Python**: v3.9 or higher
- **Docker**: v20.0 or higher (for OpenSearch)
- **Git**: For version control

### Optional Tools

- **Postman**: For API testing
- **VSCode**: Recommended IDE
- **MongoDB Compass**: GUI for MongoDB

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/mentorpath.git
cd mentorpath
```

### 2. Backend Setup

```bash
cd backend

# Install dependencies
npm install

# Create .env file
cp .env.example .env

# Edit .env with your configuration
# MONGODB_URI=mongodb://localhost:27017/mentorpath
# PORT=5000
# JWT_SECRET=your-secure-secret-key

# Run database migrations (if any)
npm run migrations

# Start development server
npm run dev
```

### 3. Frontend Setup

```bash
cd ../frontend

# Install dependencies
npm install

# Create .env file
cp .env.example .env

# Edit .env with API URL
# VITE_API_URL=http://localhost:5000/api

# Start development server
npm run dev
```

### 4. OpenSearch Setup

```bash
cd ../search-engine/docker

# Start OpenSearch and Dashboards
docker-compose up -d

# Initialize indices
cd ../scripts
bash init-indices.sh

# Verify health
bash health-check.sh
```

### 5. Python Scraper Setup

```bash
cd ../../scraper

# Create and activate virtual environment
python -m venv venv

# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

---

## Quick Start

### Starting All Services

**Terminal 1 - Backend:**
```bash
cd backend
npm run dev
# Server running at http://localhost:5000
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
# Frontend running at http://localhost:5173
```

**Terminal 3 - OpenSearch (if needed):**
```bash
cd search-engine/docker
docker-compose up
# OpenSearch at http://localhost:9200
# Dashboards at http://localhost:5601
```

**Terminal 4 - Scraper (optional):**
```bash
cd scraper
source venv/bin/activate  # or venv\Scripts\activate on Windows
python main.py
```

### Access the Application

- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:5000/api
- **OpenSearch**: http://localhost:9200
- **Dashboards**: http://localhost:5601

---

## Configuration

### Backend Configuration (.env)

```env
# Server
PORT=5000
NODE_ENV=development

# Database
MONGODB_URI=mongodb://localhost:27017/mentorpath
MONGODB_USER=
MONGODB_PASSWORD=

# Authentication
JWT_SECRET=your-super-secret-key-change-in-production
JWT_EXPIRE=7d
REFRESH_TOKEN_SECRET=your-refresh-secret

# Email (Optional)
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-password

# CORS
CORS_ORIGIN=http://localhost:5173

# Search Engine
OPENSEARCH_URL=http://localhost:9200
OPENSEARCH_USERNAME=admin
OPENSEARCH_PASSWORD=admin

# Redis (Optional)
REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_PASSWORD=

# AWS S3 (Optional, for file uploads)
AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
AWS_S3_BUCKET=
```

### Frontend Configuration (.env)

```env
# API Configuration
VITE_API_URL=http://localhost:5000/api

# App Configuration
VITE_APP_NAME=MentorPath
VITE_APP_VERSION=1.0.0

# Feature Flags
VITE_ENABLE_ANALYTICS=false
VITE_DEBUG_MODE=true
```

---

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `POST /api/auth/logout` - Logout user
- `POST /api/auth/forgot-password` - Request password reset
- `POST /api/auth/reset-password/:token` - Reset password

### Careers
- `GET /api/careers` - Get all careers with pagination
- `GET /api/careers/:careerId` - Get career details
- `GET /api/careers/search` - Search careers
- `GET /api/careers/industry/:industry` - Get careers by industry

### Roadmaps
- `GET /api/roadmaps` - Get all roadmaps
- `GET /api/roadmaps/:roadmapId` - Get roadmap details
- `POST /api/roadmaps/:roadmapId/enroll` - Enroll in roadmap

### Courses
- `GET /api/courses` - Get all courses
- `GET /api/courses/:courseId` - Get course details
- `POST /api/courses/:courseId/enroll` - Enroll in course
- `POST /api/courses/:courseId/rate` - Rate course

### Mentors
- `GET /api/mentors` - Get all mentors
- `GET /api/mentors/:mentorId` - Get mentor profile
- `POST /api/mentors/:mentorId/request` - Request mentor

### Certifications
- `GET /api/certifications` - Get all certifications
- `GET /api/certifications/:certId` - Get certification
- `POST /api/certifications/:certId/earn` - Earn certification

### Search
- `GET /api/search` - Global search
- `GET /api/search/advanced` - Advanced search
- `GET /api/search/autocomplete` - Search autocomplete

For detailed API documentation, see [API_DOCUMENTATION.md](./API_DOCUMENTATION.md)

---

## Database

### MongoDB Collections

- **users**: User profiles and authentication data
- **careers**: Career information and requirements
- **roadmaps**: Learning roadmaps with steps
- **courses**: Course information and enrollment
- **mentors**: Mentor profiles and expertise
- **certifications**: Certification data and demand
- **enrollments**: User course/roadmap enrollments

### Schema Relationships

See [DEVELOPMENT_GUIDELINES.md](./DEVELOPMENT_GUIDELINES.md#database-design)

---

## Testing

### Backend Tests

```bash
cd backend

# Run all tests
npm test

# Run specific test file
npm test -- courses.test.js

# Run with coverage
npm test -- --coverage
```

### Frontend Tests

```bash
cd frontend

# Run all tests
npm test

# Run in watch mode
npm test -- --watch

# Generate coverage report
npm test -- --coverage
```

---

## Contributing

### Development Workflow

1. Create a feature branch: `git checkout -b feature/new-feature`
2. Make changes and commit: `git commit -am 'Add new feature'`
3. Push to branch: `git push origin feature/new-feature`
4. Submit a pull request

### Code Standards

- Follow [ESLint](../.eslintrc.json) rules
- Write unit tests for new features
- Update documentation
- Keep commits atomic and well-described

See [DEVELOPMENT_GUIDELINES.md](./DEVELOPMENT_GUIDELINES.md) for detailed standards.

---

## Troubleshooting

### MongoDB Connection Failed

```bash
# Ensure MongoDB is running
mongod

# Check connection string in .env
MONGODB_URI=mongodb://localhost:27017/mentorpath
```

### CORS Errors

- Ensure frontend URL is in CORS whitelist
- Check backend CORS configuration in `app.js`
- Ensure credentials mode is correct

### Port Already in Use

```bash
# Find process using port 5000
lsof -i :5000

# Kill process
kill -9 <PID>

# Or use different port
PORT=5001 npm run dev
```

### OpenSearch Not Starting

```bash
# Check Docker is running
docker ps

# View logs
docker logs search-engine-opensearch-1

# Restart containers
docker-compose restart
```

For more troubleshooting, see [SETUP.txt](./SETUP.txt#troubleshooting)

---

## Performance Optimization

### Frontend
- Code splitting with lazy loading
- Image optimization
- CSS minification
- API response caching

### Backend
- Database indexing
- Query optimization
- Rate limiting
- Response compression

### Docker/OpenSearch
- Resource allocation
- Index optimization
- Cluster configuration

---

## Security

### Key Security Features

- ✅ JWT authentication with expiration
- ✅ Password hashing with bcrypt
- ✅ CORS protection
- ✅ Rate limiting
- ✅ Input validation & sanitization
- ✅ SQL injection prevention
- ✅ XSS protection
- ✅ CSRF tokens
- ✅ Helmet security headers
- ✅ HTTPS ready

### Security Best Practices

1. Keep dependencies updated: `npm audit fix`
2. Use strong JWT secrets
3. Implement rate limiting in production
4. Enable HTTPS in production
5. Regular security audits
6. Keep `.env` files secure
7. Use environment-specific configs

---

## Deployment

### Heroku Deployment

```bash
# Create Heroku app
heroku create mentorpath-app

# Set environment variables
heroku config:set JWT_SECRET=your-secret-key
heroku config:set MONGODB_URI=your-mongodb-uri

# Deploy
git push heroku main
```

### AWS Deployment

See deployment guides in documentation.

### Docker Deployment

```bash
# Build Docker image
docker build -t mentorpath-backend .

# Run container
docker run -p 5000:5000 mentorpath-backend
```

---

## License

This project is licensed under the MIT License - see LICENSE file for details.

---

## Support

### Getting Help

- 📧 Email: support@mentorpath.com
- 💬 Discussion Forum: [Coming Soon]
- 🐛 Issues: [GitHub Issues](https://github.com/yourusername/mentorpath/issues)
- 📚 Documentation: [Documentation Site](https://docs.mentorpath.com)

### Additional Resources

- [API Documentation](./API_DOCUMENTATION.md)
- [Development Guidelines](./DEVELOPMENT_GUIDELINES.md)
- [Setup Instructions](./SETUP.txt)
- [Project Structure](./PROJECT_STRUCTURE.txt)

---

## Roadmap

### Phase 1 (Q1 2024)
- ✅ Core platform setup
- [ ] User authentication and profiles
- [ ] Career discovery module
- [ ] Basic course integration

### Phase 2 (Q2 2024)
- [ ] Mentorship matching algorithm
- [ ] Personalized roadmaps
- [ ] Advanced search functionality
- [ ] Mobile app

### Phase 3 (Q3 2024)
- [ ] AI-powered recommendations
- [ ] Video conferencing for mentorship
- [ ] Industry partnerships
- [ ] Certifications marketplace

---

## Team

- **Project Lead**: [Your Name]
- **Backend Developer**: [Name]
- **Frontend Developer**: [Name]
- **Database Administrator**: [Name]

---

## Acknowledgments

- Built with [Next.js](https://nextjs.org/), [React](https://reactjs.org/), and [Node.js](https://nodejs.org/)
- Powered by [MongoDB](https://www.mongodb.com/) and [OpenSearch](https://opensearch.org/)
- Thanks to all contributors

---

**Last Updated**: 2024  
**Version**: 1.0.0  
**Status**: Under Active Development

---

## Quick Links

| Link | Description |
|------|-------------|
| [API Docs](./API_DOCUMENTATION.md) | Complete API reference |
| [Dev Guidelines](./DEVELOPMENT_GUIDELINES.md) | Coding standards |
| [Setup Guide](./SETUP.txt) | Installation guide |
| [Project Structure](./PROJECT_STRUCTURE.txt) | Directory overview |
| [GitHub](https://github.com/yourusername/mentorpath) | Source code |

---

Made with ❤️ for the education community
