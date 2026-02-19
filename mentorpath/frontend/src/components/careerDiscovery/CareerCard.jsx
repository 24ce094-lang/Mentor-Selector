import React from 'react';
import '../../styles/components/career-card.css';

const CareerCard = ({ career, onSelect }) => {
  return (
    <div className="career-card" onClick={() => onSelect(career.id)}>
      <div className="card-header">
        <h3>{career.title}</h3>
        <span className="badge-primary">{career.industry}</span>
      </div>
      
      <p className="card-description">{career.description}</p>
      
      <div className="card-stats">
        <div className="stat">
          <span className="label">Demand</span>
          <span className={`value demand-${career.demand}`}>{career.demand}</span>
        </div>
        <div className="stat">
          <span className="label">Avg Salary</span>
          <span className="value">${career.salary?.min}k - ${career.salary?.max}k</span>
        </div>
      </div>
      
      <div className="card-skills">
        {career.skills?.slice(0, 3).map((skill, idx) => (
          <span key={idx} className="skill-tag">{skill}</span>
        ))}
      </div>
      
      <button className="btn-outline" onClick={(e) => {
        e.stopPropagation();
        onSelect(career.id);
      }}>
        Explore
      </button>
    </div>
  );
};

export default CareerCard;
