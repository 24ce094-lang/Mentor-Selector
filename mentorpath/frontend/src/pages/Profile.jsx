import React from 'react';
import '../styles/pages/profile.css';

const ProfilePage = () => {
  return (
    <main className="profile-page">
      <h1>My Profile</h1>
      <div className="profile-container">
        <div className="profile-header">
          <img src="https://via.placeholder.com/150" alt="Profile" className="profile-pic" />
          <div className="profile-info">
            <h2>John Doe</h2>
            <p>john@example.com</p>
          </div>
        </div>
        <div className="profile-content">
          <div className="profile-section">
            <h3>Bio</h3>
            <p>Add your bio here...</p>
          </div>
          <div className="profile-section">
            <h3>Skills</h3>
            <div className="skills-list">
              <span>React</span>
              <span>Node.js</span>
              <span>MongoDB</span>
            </div>
          </div>
          <div className="profile-section">
            <h3>Certifications</h3>
            <p>No certifications yet</p>
          </div>
        </div>
      </div>
    </main>
  );
};

export default ProfilePage;
