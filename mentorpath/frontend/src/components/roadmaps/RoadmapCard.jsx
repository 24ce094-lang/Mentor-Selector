import React from 'react';
import '../../styles/components/roadmap-card.css';

const RoadmapCard = ({ roadmap, onEnroll }) => {
  const progress = Math.floor((roadmap.completedSteps / roadmap.totalSteps) * 100);

  return (
    <div className="roadmap-card">
      <div className="card-header">
        <h3>{roadmap.title}</h3>
        <span className={`badge-${roadmap.difficulty}`}>{roadmap.difficulty}</span>
      </div>
      
      <p className="description">{roadmap.description}</p>
      
      <div className="roadmap-steps">
        <span className="steps-info">
          {roadmap.completedSteps} of {roadmap.totalSteps} steps completed
        </span>
        <div className="progress-bar">
          <div className="progress-fill" style={{ width: `${progress}%` }}></div>
        </div>
      </div>
      
      <div className="roadmap-meta">
        <span>⏱️ {roadmap.duration}</span>
        <span>📚 {roadmap.totalSteps} Steps</span>
        <span>👤 {roadmap.enrolledCount} Enrolled</span>
      </div>
      
      <button 
        className={`btn-primary${progress > 0 ? '-secondary' : ''}`}
        onClick={() => onEnroll(roadmap.id)}
      >
        {progress > 0 ? 'Continue Learning' : 'Start Roadmap'}
      </button>
    </div>
  );
};

export default RoadmapCard;
