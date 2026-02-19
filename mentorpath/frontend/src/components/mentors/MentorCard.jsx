import React from 'react';
import '../../styles/components/mentor-card.css';

const MentorCard = ({ mentor, onConnect }) => {
  return (
    <div className="mentor-card">
      <div className="mentor-header">
        <img src={mentor.image || 'https://via.placeholder.com/150'} alt={mentor.name} className="mentor-avatar" />
        <div className="mentor-info">
          <h3>{mentor.name}</h3>
          <p className="expertise">{mentor.expertise?.join(', ')}</p>
        </div>
      </div>
      
      <div className="mentor-stats">
        <div className="stat">
          <span>⭐ Rating</span>
          <strong>{mentor.rating}/5</strong>
        </div>
        <div className="stat">
          <span>👥 Mentees</span>
          <strong>{mentor.mentees?.length || 0}</strong>
        </div>
        <div className="stat">
          <span>💼 Experience</span>
          <strong>{mentor.experience}y</strong>
        </div>
      </div>
      
      <p className="bio">{mentor.bio}</p>
      
      <div className="mentor-rate">
        <span className="label">Hourly Rate</span>
        <span className="price">${mentor.hourlyRate}/hr</span>
      </div>
      
      <button className="btn-primary" onClick={() => onConnect(mentor.id)}>
        Connect with Mentor
      </button>
    </div>
  );
};

export default MentorCard;
