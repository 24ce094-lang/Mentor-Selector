import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import '../../styles/components/header.css';

const Header = ({ user, onLogout }) => {
  const location = useLocation();

  const navItems = [
    { label: 'Domains', to: '/domains' },
    { label: 'Mentors', to: '/mentors' },
    { label: 'Courses', to: '/courses' },
    { label: 'Certifications', to: '/certifications' },
  ];

  return (
    <header className="header">
      <div className="header-container">
        <Link to="/" className="header-logo">
          MentorPath
        </Link>

        <nav className="header-nav">
          <ul className="nav-list">
            {navItems.map((item) => (
              <li key={item.to}>
                <Link to={item.to} className={location.pathname.startsWith(item.to) ? 'is-active' : ''}>
                  {item.label}
                </Link>
              </li>
            ))}
          </ul>
        </nav>

        <div className="header-user">
          {user ? (
            <>
              <span className="header-user-name">{user.name}</span>
              <button type="button" className="header-outline-btn" onClick={onLogout}>Logout</button>
            </>
          ) : (
            <>
              <Link to="/login" className="btn-login">Login</Link>
              <Link to="/signup" className="btn-signup">Sign Up</Link>
            </>
          )}
        </div>
      </div>
    </header>
  );
};

export default Header;
