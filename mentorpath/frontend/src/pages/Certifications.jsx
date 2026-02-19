import React from 'react';
import '../styles/pages/certifications.css';

const CertificationsPage = () => {
  return (
    <main className="certifications-page">
      <h1>Certifications</h1>
      <div className="cert-filters">
        <input type="text" placeholder="Search certifications..." />
        <select>
          <option>All Providers</option>
          <option>AWS</option>
          <option>Google Cloud</option>
          <option>Microsoft Azure</option>
        </select>
      </div>
      <div className="cert-grid">
        {/* Certification cards will be rendered here */}
      </div>
    </main>
  );
};

export default CertificationsPage;
