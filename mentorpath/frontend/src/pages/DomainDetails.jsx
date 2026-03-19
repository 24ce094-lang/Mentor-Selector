import React, { useState, useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import { domainDiscoveryService } from '../services/domainDiscovery';
import '../styles/pages/domainDetails.css';

const DomainDetails = () => {
  const { name } = useParams();
  const [domain, setDomain] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchDomainDetails = async () => {
      try {
        setLoading(true);
        const response = await domainDiscoveryService.getDomainByName(name);
        setDomain(response.data);
        setError(null);
      } catch (err) {
        console.error('Error fetching domain details:', err);
        setError(err.response?.data?.message || 'Failed to load domain details. Please try again later.');
      } finally {
        setLoading(false);
      }
    };

    fetchDomainDetails();
  }, [name]);

  if (loading) {
    return (
      <div className="domain-details-container loading-state">
        <div className="loader"></div>
        <p>Fetching the latest roadmap for {name}...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="domain-details-container error-state">
        <h2>Oops!</h2>
        <p>{error}</p>
        <Link to="/domains" className="back-btn">Back to Domains</Link>
      </div>
    );
  }

  if (!domain) return null;

  return (
    <div className="domain-details-container">
      <header className="hero-section">
        <h1>{domain.name}</h1>
        <p className="intro-text">{domain.introduction || domain.description}</p>
      </header>

      <div className="details-grid">
        <section className="main-content">
          <h2 className="section-title">Learning Roadmap</h2>
          <div className="roadmap-container">
            {domain.roadmap && domain.roadmap.map((step, index) => (
              <div key={index} className="roadmap-card">
                <h3>{step.title}</h3>
                <p>{step.description}</p>
                <div className="resource-list">
                  {step.resources && step.resources.map((res, ridx) => (
                    <a 
                      key={ridx} 
                      href={res.link} 
                      target="_blank" 
                      rel="noopener noreferrer" 
                      className="resource-link"
                      title={`Open ${res.name} on ${res.platform}`}
                    >
                      {res.name} ({res.platform})
                    </a>
                  ))}
                </div>
              </div>
            ))}
          </div>
          
          <div style={{ marginTop: '3rem' }}>
            <h2 className="section-title">Future Scope</h2>
            <div className="info-card">
              <p>{domain.future_scope}</p>
            </div>
          </div>
        </section>

        <aside className="sidebar">
          <div className="info-card">
            <h4>Prerequisites</h4>
            <div className="tag-list">
              {domain.prerequisites && domain.prerequisites.map((item, idx) => (
                <span key={idx} className="tag">{item}</span>
              ))}
            </div>
          </div>

          <div className="info-card">
            <h4>Current Trends</h4>
            <div className="tag-list">
              {domain.current_trends && domain.current_trends.map((trend, idx) => (
                <span key={idx} className="tag">{trend}</span>
              ))}
            </div>
          </div>

          <div className="info-card">
            <h4>Common Job Roles</h4>
            <div className="tag-list">
              {domain.job_roles && domain.job_roles.map((role, idx) => (
                <span key={idx} className="tag">{role}</span>
              ))}
            </div>
          </div>
        </aside>
      </div>
    </div>
  );
};

export default DomainDetails;
