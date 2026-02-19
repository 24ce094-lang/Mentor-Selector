import React from 'react';
import '../../styles/components/navigation.css';

const Navigation = () => {
  return (
    <nav className="navigation">
      <div className="nav-container">
        <div className="nav-brand">
          <h2>MentorPath</h2>
        </div>
        <div className="nav-menu">
          <a href="/" className="nav-link">Home</a>
          <a href="/explore" className="nav-link">Explore</a>
          <a href="/learn" className="nav-link">Learn</a>
          <a href="/community" className="nav-link">Community</a>
        </div>
      </div>
    </nav>
  );
};

export default Navigation;
