import React from 'react';
import '../styles/pages/roadmaps.css';

const RoadmapsPage = () => {
  return (
    <main className="roadmaps-page">
      <h1>Learning Roadmaps</h1>
      <div className="roadmap-filters">
        <input type="text" placeholder="Search roadmaps..." />
        <select>
          <option>All Levels</option>
          <option>Beginner</option>
          <option>Intermediate</option>
          <option>Advanced</option>
        </select>
      </div>
      <div className="roadmap-grid">
        {/* Roadmap cards will be rendered here */}
      </div>
    </main>
  );
};

export default RoadmapsPage;
