import React from 'react';
import '../../styles/components/domain-card.css';

const DomainCard = ({ domain, onSelect }) => {
  return (
    <div className="domain-card" onClick={() => onSelect(domain.id)}>
      <div className="card-header">
        <h3>{domain.title}</h3>
        <span className="badge-primary">{domain.industry}</span>
      </div>

      <p className="card-description">{domain.description}</p>

      <div className="card-stats">
        <div className="stat">
          <span className="label">Demand</span>
          <span className={`value demand-${domain.demand}`}>{domain.demand}</span>
        </div>
        <div className="stat">
          <span className="label">Avg Salary</span>
          <span className="value">${domain.salary?.min}k - ${domain.salary?.max}k</span>
        </div>
      </div>

      <div className="card-skills">
        {domain.skills?.slice(0, 3).map((skill, idx) => (
          <span key={idx} className="skill-tag">{skill}</span>
        ))}
      </div>

      <button className="btn-outline" onClick={(e) => {
        e.stopPropagation();
        onSelect(domain.id);
      }}>
        Explore
      </button>
    </div>
  );
};

export default DomainCard;
