import React from 'react';
import '../styles/pages/certifications.css';

const CertificationsPage = () => {
  return (
    <main className="certifications-page">
      <h1>Certifications & Exams</h1>
      <div className="cert-filters">
        <input type="text" placeholder="Search certifications & exams..." />
        <select>
          <option>All Providers</option>
          <option>AWS</option>
          <option>Google Cloud</option>
          <option>Microsoft Azure</option>
        </select>
      </div>
      <div className="cert-grid">
        {/* Certification & Exam cards will be rendered here */}
      </div>
    </main>
  );
};

export default CertificationsPage;
