import React from 'react';
import '../styles/pages/careers.css';

const CareerDiscoveryPage = () => {
  return (
    <main className="career-discovery">
      <h1>Career Discovery</h1>
      <div className="career-filters">
        <input type="text" placeholder="Search careers..." />
        <select>
          <option>All Industries</option>
          <option>Technology</option>
          <option>Finance</option>
          <option>Healthcare</option>
        </select>
      </div>
      <div className="career-grid">
        {/* Career cards will be rendered here */}
      </div>
    </main>
  );
};

export default CareerDiscoveryPage;
