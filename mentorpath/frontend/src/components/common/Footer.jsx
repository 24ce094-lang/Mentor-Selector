import React from 'react';
import '../../styles/components/footer.css';

const Footer = () => {
  return (
    <footer className="footer">
      <div className="footer-container">
        <div className="footer-brand-block">
          <h4>MentorPath</h4>
          <p>
            A cleaner mentorship experience for students and early professionals exploring domains,
            mentors, courses, and career direction.
          </p>
        </div>

        <div className="footer-section">
          <h4>Platform</h4>
          <ul>
            <li><a href="/domains">Domain discovery</a></li>
            <li><a href="/mentors">Mentor directory</a></li>
            <li><a href="/courses">Courses</a></li>
          </ul>
        </div>

        <div className="footer-section">
          <h4>Resources</h4>
          <ul>
            <li><a href="/certifications">Certifications</a></li>
            <li><a href="/login">Sign in</a></li>
            <li><a href="/signup">Create account</a></li>
          </ul>
        </div>

        <div className="footer-section">
          <h4>Connect</h4>
          <div className="social-links">
            <a href="/">Home</a>
            <a href="/domains">Domains</a>
            <a href="/mentors">Mentors</a>
          </div>
        </div>
      </div>
      <div className="footer-bottom">
        <p>&copy; 2026 MentorPath. All rights reserved.</p>
      </div>
    </footer>
  );
};

export default Footer;
