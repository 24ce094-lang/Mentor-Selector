import React from 'react';
import '../styles/pages/mentors.css';

const MentorsPage = () => {
  return (
    <main className="mentors-page">
      <h1>Find a Mentor</h1>
      <div className="mentor-filters">
        <input type="text" placeholder="Search mentors..." />
        <select>
          <option>All Expertise</option>
          <option>Web Development</option>
          <option>Data Science</option>
          <option>Mobile Development</option>
        </select>
      </div>
      <div className="mentor-grid">
        {/* Mentor cards will be rendered here */}
      </div>
    </main>
  );
};

export default MentorsPage;
