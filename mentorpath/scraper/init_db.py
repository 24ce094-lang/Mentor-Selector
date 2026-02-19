"""
Database initialization and schema setup.

Run this script to initialize the database schema.
"""
import logging
from src.common.database import db
from src.config.settings import settings

logger = logging.getLogger(__name__)


CREATE_TABLES_SQL = """
-- Mentors table
CREATE TABLE IF NOT EXISTS mentors (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    title VARCHAR(255),
    bio TEXT,
    image_url VARCHAR(500),
    rating DECIMAL(3, 2),
    hourly_rate DECIMAL(10, 2),
    profile_url VARCHAR(500),
    expertise TEXT[],
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Courses table
CREATE TABLE IF NOT EXISTS courses (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    instructor VARCHAR(255),
    price DECIMAL(10, 2),
    duration VARCHAR(100),
    level VARCHAR(50),
    image_url VARCHAR(500),
    rating DECIMAL(3, 2),
    students INTEGER,
    topics TEXT[],
    course_url VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Roadmaps table
CREATE TABLE IF NOT EXISTS roadmaps (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    difficulty VARCHAR(50),
    duration VARCHAR(100),
    image_url VARCHAR(500),
    milestones TEXT[],
    skills TEXT[],
    roadmap_url VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Certifications table
CREATE TABLE IF NOT EXISTS certifications (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    issuer VARCHAR(255),
    description TEXT,
    duration VARCHAR(100),
    cost DECIMAL(10, 2),
    difficulty VARCHAR(50),
    prerequisites TEXT,
    image_url VARCHAR(500),
    skills TEXT[],
    cert_url VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Careers table
CREATE TABLE IF NOT EXISTS careers (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    salary_range VARCHAR(100),
    growth_rate VARCHAR(100),
    industry VARCHAR(255),
    level VARCHAR(50),
    required_skills TEXT[],
    recommended_skills TEXT[],
    career_url VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes for better performance
CREATE INDEX IF NOT EXISTS idx_mentors_name ON mentors(name);
CREATE INDEX IF NOT EXISTS idx_courses_title ON courses(title);
CREATE INDEX IF NOT EXISTS idx_roadmaps_title ON roadmaps(title);
CREATE INDEX IF NOT EXISTS idx_certifications_name ON certifications(name);
CREATE INDEX IF NOT EXISTS idx_careers_title ON careers(title);
"""


def init_database():
    """Initialize database schema."""
    logger.info("Initializing database schema...")
    
    try:
        with db.get_cursor() as cursor:
            cursor.execute(CREATE_TABLES_SQL)
        
        logger.info("✓ Database schema created successfully")
        
    except Exception as e:
        logger.error(f"✗ Error initializing database: {e}")
        raise


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    init_database()
