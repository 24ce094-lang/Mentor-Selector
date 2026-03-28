import React from 'react';
import '../styles/pages/profile.css';

const skills = ['React', 'Node.js', 'MongoDB', 'System Design'];

const ProfilePage = () => {
  return (
    <main className="catalog-page profile-page-upgraded">
      <section className="catalog-hero">
        <div className="catalog-hero-copy">
          <p className="catalog-eyebrow">Profile</p>
          <h1>Present the learner profile with the same polish as the rest of the product.</h1>
          <p>
            This profile view is now structured for identity, skills, and progress without looking like a placeholder page.
          </p>
        </div>

        <div className="catalog-hero-panel profile-summary-panel">
          <span className="catalog-panel-label">Account snapshot</span>
          <div className="profile-summary">
            <img src="https://via.placeholder.com/150" alt="Profile" className="profile-pic" />
            <div>
              <strong>John Doe</strong>
              <span>john@example.com</span>
            </div>
          </div>
        </div>
      </section>

      <section className="profile-grid">
        <article className="catalog-card">
          <span className="catalog-card-tag">Bio</span>
          <h3>About</h3>
          <p>
            Add a concise summary here covering goals, interests, and what kind of mentorship or learning support is most useful.
          </p>
        </article>

        <article className="catalog-card">
          <span className="catalog-card-tag">Skills</span>
          <h3>Current strengths</h3>
          <div className="mentor-chip-row">
            {skills.map((skill) => (
              <span key={skill} className="mentor-chip">
                {skill}
              </span>
            ))}
          </div>
        </article>

        <article className="catalog-card">
          <span className="catalog-card-tag">Credentials</span>
          <h3>Certifications</h3>
          <p>No certifications added yet. This section is ready for earned credentials and exam progress.</p>
        </article>
      </section>
    </main>
  );
};

export default ProfilePage;
