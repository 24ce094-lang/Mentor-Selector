import React from 'react';
import '../../styles/components/cert-card.css';

const CertificationCard = ({ certification, onEarn }) => {
  return (
    <div className="cert-card">
      <div className="cert-icon">
        <img src={certification.icon || 'https://via.placeholder.com/80'} alt={certification.title} />
      </div>
      
      <h3>{certification.title}</h3>
      <p className="provider">{certification.provider}</p>
      
      <p className="description">{certification.description}</p>
      
      <div className="cert-details">
        <div className="detail">
          <span className="label">Level</span>
          <span className="value">{certification.level}</span>
        </div>
        <div className="detail">
          <span className="label">Duration</span>
          <span className="value">{certification.duration}</span>
        </div>
        <div className="detail">
          <span className="label">Cost</span>
          <span className="value">${certification.cost}</span>
        </div>
      </div>
      
      <div className="cert-demand">
        <span className="label">Market Demand</span>
        <span className={`demand-${certification.demand}`}>{certification.demand}</span>
      </div>
      
      <button className="btn-primary" onClick={() => onEarn(certification.id)}>
        Earn Certification
      </button>
    </div>
  );
};

export default CertificationCard;
