import React, { useMemo, useState } from 'react';
import '../styles/pages/courses.css';

const courseData = [
  { title: 'Machine Learning Foundations', level: 'Beginner', provider: 'MentorPath Academy', description: 'A structured start for statistics, models, and portfolio-ready ML projects.' },
  { title: 'System Design Interview Prep', level: 'Advanced', provider: 'Career Sprint', description: 'Deep dive into scalable architectures, tradeoffs, and interview framing.' },
  { title: 'Product Thinking for Builders', level: 'Intermediate', provider: 'Studio PM', description: 'Learn how to define problems, prioritize well, and communicate product decisions.' },
  { title: 'Data Analytics with SQL', level: 'Beginner', provider: 'Insight Lab', description: 'Practical SQL workflows for dashboards, reporting, and analysis.' },
  { title: 'Cloud Fundamentals', level: 'Intermediate', provider: 'Cloud Track', description: 'Core concepts for deployment, infrastructure, and modern cloud workflows.' },
  { title: 'Research Writing and Applications', level: 'Advanced', provider: 'Grad Path', description: 'A focused guide to proposals, statements, and academic positioning.' },
];

const levelOptions = ['All Levels', 'Beginner', 'Intermediate', 'Advanced'];

const CoursesPage = () => {
  const [searchTerm, setSearchTerm] = useState('');
  const [level, setLevel] = useState('All Levels');

  const filteredCourses = useMemo(
    () =>
      courseData.filter((course) => {
        const matchesSearch = `${course.title} ${course.description} ${course.provider}`
          .toLowerCase()
          .includes(searchTerm.toLowerCase());
        const matchesLevel = level === 'All Levels' || course.level === level;
        return matchesSearch && matchesLevel;
      }),
    [searchTerm, level]
  );

  return (
    <main className="catalog-page">
      <section className="catalog-hero">
        <div className="catalog-hero-copy">
          <p className="catalog-eyebrow">Courses</p>
          <h1>Discover learning tracks that feel curated instead of overwhelming.</h1>
          <p>
            Browse focused courses by level and intent so users can quickly move from curiosity to a practical learning plan.
          </p>
        </div>

        <div className="catalog-hero-panel">
          <span className="catalog-panel-label">Page focus</span>
          <ul className="catalog-check-list">
            <li>Clear level-based discovery</li>
            <li>Professional course summaries</li>
            <li>Consistent card layout across the product</li>
          </ul>
        </div>
      </section>

      <section className="catalog-filter-bar">
        <div className="catalog-input-group">
          <label htmlFor="courseSearch">Search courses</label>
          <input
            id="courseSearch"
            type="text"
            placeholder="ML, product, SQL, cloud..."
            value={searchTerm}
            onChange={(event) => setSearchTerm(event.target.value)}
          />
        </div>

        <div className="catalog-input-group catalog-input-group-compact">
          <label htmlFor="courseLevel">Level</label>
          <select id="courseLevel" value={level} onChange={(event) => setLevel(event.target.value)}>
            {levelOptions.map((item) => (
              <option key={item} value={item}>
                {item}
              </option>
            ))}
          </select>
        </div>
      </section>

      {filteredCourses.length > 0 ? (
        <section className="catalog-grid">
          {filteredCourses.map((course) => (
            <article key={course.title} className="catalog-card">
              <span className="catalog-card-tag">{course.level}</span>
              <h3>{course.title}</h3>
              <p>{course.description}</p>
              <div className="catalog-card-footer">
                <span>{course.provider}</span>
                <strong>View course</strong>
              </div>
            </article>
          ))}
        </section>
      ) : (
        <section className="catalog-state-card">
          <h2>No courses found</h2>
          <p>Try changing the search term or level filter.</p>
        </section>
      )}
    </main>
  );
};

export default CoursesPage;
