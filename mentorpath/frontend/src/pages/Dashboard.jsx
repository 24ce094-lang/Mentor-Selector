import React from 'react';
import '../styles/pages/dashboard.css';

const DashboardPage = () => {
  return (
    <main className="dashboard-page">
      <h1>Dashboard</h1>
      <div className="dashboard-grid">
        <div className="dashboard-card">
          <h3>Active Courses</h3>
          <p>5</p>
        </div>
        <div className="dashboard-card">
          <h3>Completed Courses</h3>
          <p>12</p>
        </div>
        <div className="dashboard-card">
          <h3>Certificates Earned</h3>
          <p>8</p>
        </div>
        <div className="dashboard-card">
          <h3>Learning Streak</h3>
          <p>15 days</p>
        </div>
      </div>
    </main>
  );
};

export default DashboardPage;
