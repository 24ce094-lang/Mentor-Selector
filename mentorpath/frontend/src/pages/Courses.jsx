import React from 'react';
import '../styles/pages/courses.css';

const CoursesPage = () => {
  return (
    <main className="courses-page">
      <h1>Courses</h1>
      <div className="course-filters">
        <input type="text" placeholder="Search courses..." />
        <select>
          <option>All Levels</option>
          <option>Beginner</option>
          <option>Intermediate</option>
          <option>Advanced</option>
        </select>
      </div>
      <div className="course-grid">
        {/* Course cards will be rendered here */}
      </div>
    </main>
  );
};

export default CoursesPage;
