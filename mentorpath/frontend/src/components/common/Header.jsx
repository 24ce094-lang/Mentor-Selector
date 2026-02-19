import React from 'react';
import '../../styles/components/header.css';

const Header = ({ user, onLogout }) => {
  return (
    <header className="header">
      <div className="header-container">
        <div className="header-logo">
          <h1>MentorPath</h1>
        </div>
        <nav className="header-nav">
          <ul className="nav-list">
            <li><a href="/">Home</a></li>
            <li><a href="/careers">Careers</a></li>
            <li><a href="/roadmaps">Roadmaps</a></li>
            <li><a href="/courses">Courses</a></li>
            <li><a href="/mentors">Mentors</a></li>
            <li><a href="/certifications">Certifications</a></li>
          </ul>
        </nav>
        <div className="header-user">
          {user ? (
            <>
              <span>{user.name}</span>
              <button onClick={onLogout}>Logout</button>
            </>
          ) : (
            <>
              <a href="/login" className="btn-login">Login</a>
              <a href="/signup" className="btn-signup">Sign Up</a>
            </>
          )}
        </div>
      </div>
    </header>
  );
};

export default Header;
