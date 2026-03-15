import React from 'react';
import '../styles/pages/domains.css';

const DomainDiscoveryPage = () => {
  return (
    <main className="domain-discovery">
      <h1>Domain Discovery</h1>
      <div className="domain-filters">
        <input type="text" placeholder="Search domains..." />
        <select>
          <option>All Industries</option>
          <option>Technology</option>
          <option>Finance</option>
          <option>Healthcare</option>
        </select>
      </div>
      <div className="domain-grid">
        {/* Domain cards will be rendered here */}
      </div>
    </main>
  );
};

export default DomainDiscoveryPage;
