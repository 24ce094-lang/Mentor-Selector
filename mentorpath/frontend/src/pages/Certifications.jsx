import React, { useMemo, useState } from 'react';
import '../styles/pages/certifications.css';

const certificationData = [
  { title: 'AWS Certified Cloud Practitioner', provider: 'AWS', difficulty: 'Beginner', description: 'A strong first certification for cloud concepts, services, and industry vocabulary.' },
  { title: 'Google Associate Cloud Engineer', provider: 'Google Cloud', difficulty: 'Intermediate', description: 'Validates operational cloud skills including deployment, monitoring, and environment setup.' },
  { title: 'Microsoft Azure Fundamentals', provider: 'Microsoft Azure', difficulty: 'Beginner', description: 'Introduces Azure services, pricing models, governance, and cloud adoption basics.' },
  { title: 'TensorFlow Developer Certificate', provider: 'Google', difficulty: 'Advanced', description: 'A practical credential for model building, training, and ML implementation workflows.' },
  { title: 'Scrum Product Owner', provider: 'Scrum Alliance', difficulty: 'Intermediate', description: 'Useful for product and delivery professionals working in agile product teams.' },
  { title: 'Certified Kubernetes Application Developer', provider: 'CNCF', difficulty: 'Advanced', description: 'A hands-on certification for modern application deployment and container orchestration.' },
];

const providerOptions = ['All Providers', 'AWS', 'Google Cloud', 'Microsoft Azure', 'Google', 'Scrum Alliance', 'CNCF'];

const CertificationsPage = () => {
  const [searchTerm, setSearchTerm] = useState('');
  const [provider, setProvider] = useState('All Providers');

  const filteredCertifications = useMemo(
    () =>
      certificationData.filter((item) => {
        const matchesSearch = `${item.title} ${item.description} ${item.provider}`
          .toLowerCase()
          .includes(searchTerm.toLowerCase());
        const matchesProvider = provider === 'All Providers' || item.provider === provider;
        return matchesSearch && matchesProvider;
      }),
    [searchTerm, provider]
  );

  return (
    <main className="catalog-page">
      <section className="catalog-hero">
        <div className="catalog-hero-copy">
          <p className="catalog-eyebrow">Certifications and exams</p>
          <h1>Present professional credentials with the same clarity as the rest of the platform.</h1>
          <p>
            Help users evaluate certifications by provider, level, and practical value without dumping them into a plain list.
          </p>
        </div>

        <div className="catalog-hero-panel">
          <span className="catalog-panel-label">What users can do here</span>
          <ul className="catalog-check-list">
            <li>Search by provider or topic</li>
            <li>Compare exam options quickly</li>
            <li>Identify beginner and advanced paths</li>
          </ul>
        </div>
      </section>

      <section className="catalog-filter-bar">
        <div className="catalog-input-group">
          <label htmlFor="certSearch">Search certifications</label>
          <input
            id="certSearch"
            type="text"
            placeholder="AWS, Azure, Kubernetes..."
            value={searchTerm}
            onChange={(event) => setSearchTerm(event.target.value)}
          />
        </div>

        <div className="catalog-input-group catalog-input-group-compact">
          <label htmlFor="certProvider">Provider</label>
          <select id="certProvider" value={provider} onChange={(event) => setProvider(event.target.value)}>
            {providerOptions.map((item) => (
              <option key={item} value={item}>
                {item}
              </option>
            ))}
          </select>
        </div>
      </section>

      {filteredCertifications.length > 0 ? (
        <section className="catalog-grid">
          {filteredCertifications.map((item) => (
            <article key={item.title} className="catalog-card">
              <span className="catalog-card-tag">{item.difficulty}</span>
              <h3>{item.title}</h3>
              <p>{item.description}</p>
              <div className="catalog-card-footer">
                <span>{item.provider}</span>
                <strong>View details</strong>
              </div>
            </article>
          ))}
        </section>
      ) : (
        <section className="catalog-state-card">
          <h2>No certifications found</h2>
          <p>Try a different provider or search keyword.</p>
        </section>
      )}
    </main>
  );
};

export default CertificationsPage;
