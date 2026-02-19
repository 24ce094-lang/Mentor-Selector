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
        <button onClick={() => navigate('/careers')} className="btn-primary">
          Start Exploring
        </button>
      </section>
      
      <section className="features">
        <div className="feature-card">
          <h3>Career Discovery</h3>
          <p>Explore diverse career paths and find your perfect match</p>
        </div>
        <div className="feature-card">
          <h3>Learning Roadmaps</h3>
          <p>Follow structured learning paths designed by experts</p>
        </div>
        <div className="feature-card">
          <h3>Expert Mentors</h3>
          <p>Get personalized guidance from industry professionals</p>
        </div>
      </section>
    </main>
  );
};

export default HomePage;
