import React from 'react';
import '../../styles/components/course-card.css';

const CourseCard = ({ course, onEnroll }) => {
  return (
    <div className="course-card">
      <div className="card-image">
        <img src={course.image || 'https://via.placeholder.com/280x160'} alt={course.title} />
        <span className="badge-success">{course.level}</span>
      </div>
      
      <div className="card-content">
        <h3>{course.title}</h3>
        <p className="provider">{course.provider}</p>
        
        <div className="card-rating">
          <span className="stars">⭐ {course.rating}/5</span>
          <span className="students">👥 {course.students} students</span>
        </div>
        
        <p className="description">{course.description}</p>
        
        <div className="card-footer">
          <span className="duration">⏱️ {course.duration}</span>
          <span className="price">${course.price}</span>
        </div>
      </div>
      
      <button className="btn-primary" onClick={() => onEnroll(course.id)}>
        Enroll Now
      </button>
    </div>
  );
};

export default CourseCard;
