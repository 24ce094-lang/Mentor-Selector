import React from 'react';
import { useNavigate } from 'react-router-dom';
import '../styles/pages/home.css';

const HomePage = () => {
  const navigate = useNavigate();

  return (
    <main className="home-page">
      <section className="hero">
        <h1>Welcome to MentorPath</h1>
        <p>Discover your career path with guidance from industry experts</p>
        <div style={{ display: 'flex', gap: '1rem', flexWrap: 'wrap' }}>
          <button onClick={() => navigate('/mentors')} className="btn-primary">
            Find Mentors
          </button>
          <button onClick={() => navigate('/domains')} className="btn-secondary">
            Explore Domains
          </button>
          <button onClick={() => navigate('/courses')} className="btn-secondary">
            View Courses
          </button>
        </div>
      </section>

      <section className="features">
        <div className="feature-card">
          <h3>Expert Mentors</h3>
          <p>Get personalized guidance from industry professionals from top IITs</p>
        </div>
        <div className="feature-card">
          <h3>Domain Discovery</h3>
          <p>Explore diverse domains and find your perfect match</p>
        </div>
        <div className="feature-card">
          <h3>Search & Connect</h3>
          <p>Search mentors by expertise, institution, and connect with them</p>
        </div>
      </section>
    </main>
  );
};

export default HomePage;
