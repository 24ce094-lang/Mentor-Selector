import React from 'react';
import '../styles/pages/dashboard.css';

const stats = [
  { label: 'Active courses', value: '5' },
  { label: 'Completed courses', value: '12' },
  { label: 'Certificates earned', value: '8' },
  { label: 'Learning streak', value: '15 days' },
];

const DashboardPage = () => {
  return (
    <main className="catalog-page dashboard-page-upgraded">
      <section className="catalog-hero">
        <div className="catalog-hero-copy">
          <p className="catalog-eyebrow">Dashboard</p>
          <h1>Turn progress into a cleaner, more motivating overview.</h1>
          <p>
            This dashboard now fits the same professional visual system as the rest of MentorPath while keeping the information easy to scan.
          </p>
        </div>

        <div className="catalog-hero-panel">
          <span className="catalog-panel-label">Progress snapshot</span>
          <ul className="catalog-check-list">
            <li>Track learning activity</li>
            <li>Review completed work</li>
            <li>Keep momentum visible</li>
          </ul>
        </div>
      </section>

      <section className="dashboard-stats-grid">
        {stats.map((item) => (
          <article key={item.label} className="catalog-card dashboard-stat-card">
            <span className="catalog-card-tag">Metric</span>
            <h3>{item.value}</h3>
            <p>{item.label}</p>
          </article>
        ))}
      </section>
    </main>
  );
};

export default DashboardPage;
