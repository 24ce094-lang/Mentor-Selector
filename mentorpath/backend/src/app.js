import express from 'express';
import cors from 'cors';
import helmet from 'helmet';
import morgan from 'morgan';
import { fileURLToPath } from 'url';
import { dirname } from 'path';
import authRoutes from './routes/authRoutes.js'

import mentorSearchRoutes from './routes/mentorSearch.routes.js';
import mentorsRoutes from './routes/mentors.routes.js';
import domainsRoutes from './routes/domains.routes.js';
import coursesRoutes from './routes/courses.routes.js';
import certificationsRoutes from './routes/certifications.routes.js';
import authRoutes from './routes/auth.routes.js';

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);

const app = express();

// CORS - allow default policy (any origin)
app.use(cors());
app.options('*', cors());

// Security Middleware
app.use(helmet());

// Body Parser Middleware
app.use(express.json({ limit: process.env.MAX_REQUEST_SIZE || '50mb' }));
app.use(express.urlencoded({ limit: process.env.MAX_REQUEST_SIZE || '50mb', extended: true }));

// Logging Middleware
app.use(morgan('combined'));

// Health Check Endpoint
app.get('/health', (req, res) => {
  res.status(200).json({
    status: 'OK',
    message: 'MentorPath Backend is running',
    timestamp: new Date().toISOString()
  });
});

// API Routes
app.get('/api', (req, res) => {
  res.json({ message: 'Welcome to MentorPath API' });
});
// Auth Routes
app.use('/api/auth', authRoutes);

app.use('/api/mentors', mentorsRoutes);
app.use('/api/domains', domainsRoutes);
app.use('/api/courses', coursesRoutes);
app.use('/api/certifications', certificationsRoutes);
app.use('/api/auth', authRoutes);

// Mentor Search OpenSearch integration
app.use('/api/search', mentorSearchRoutes);

// 404 Handler
app.use((req, res) => {
  res.status(404).json({
    success: false,
    message: 'Route not found',
    path: req.originalUrl
  });
});

// Error Handler
app.use((err, req, res, next) => {
  console.error(err.stack);
  res.status(err.status || 500).json({
    success: false,
    message: err.message || 'Internal Server Error',
    ...(process.env.NODE_ENV === 'development' && { stack: err.stack })
  });
});

export default app;
