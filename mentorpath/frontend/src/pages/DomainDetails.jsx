import React, { useEffect, useState } from 'react';
import { Link, useParams } from 'react-router-dom';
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
      <main className="catalog-page">
        <section className="catalog-state-card">
          <h2>Loading roadmap</h2>
          <p>Fetching the latest roadmap for {name}.</p>
        </section>
      </main>
    );
  }

  if (error) {
    return (
      <main className="catalog-page">
        <section className="catalog-state-card catalog-state-card-error">
          <h2>Unable to load domain</h2>
          <p>{error}</p>
          <Link to="/domains" className="domain-back-link">Back to domains</Link>
        </section>
      </main>
    );
  }

  if (!domain) return null;

  return (
    <main className="catalog-page domain-detail-page">
      <section className="catalog-hero domain-detail-hero">
        <div className="catalog-hero-copy">
          <p className="catalog-eyebrow">Domain roadmap</p>
          <h1>{domain.name}</h1>
          <p>{domain.introduction || domain.description}</p>
        </div>

        <div className="catalog-hero-panel">
          <span className="catalog-panel-label">Quick overview</span>
          <ul className="catalog-check-list">
            <li>{domain.prerequisites?.length || 0} prerequisite areas</li>
            <li>{domain.current_trends?.length || 0} current trends</li>
            <li>{domain.job_roles?.length || 0} common job roles</li>
          </ul>
        </div>
      </section>

      <section className="domain-detail-layout">
        <div className="domain-main-column">
          <article className="catalog-card domain-feature-card">
            <span className="catalog-card-tag">Roadmap</span>
            <h3>Learning roadmap</h3>
            <div className="domain-roadmap-list">
              {domain.roadmap?.map((step, index) => (
                <div key={`${step.title}-${index}`} className="domain-roadmap-step">
                  <div className="domain-roadmap-index">0{index + 1}</div>
                  <div>
                    <h4>{step.title}</h4>
                    <p>{step.description}</p>
                    {step.resources?.length ? (
                      <div className="domain-resource-list">
                        {step.resources.map((resource, resourceIndex) => (
                          <a
                            key={`${resource.name}-${resourceIndex}`}
                            href={resource.link}
                            target="_blank"
                            rel="noopener noreferrer"
                            className="domain-resource-link"
                          >
                            {resource.name} ({resource.platform})
                          </a>
                        ))}
                      </div>
                    ) : null}
                  </div>
                </div>
              ))}
            </div>
          </article>

          <article className="catalog-card domain-feature-card">
            <span className="catalog-card-tag">Opportunity</span>
            <h3>Future scope</h3>
            <p>{domain.future_scope}</p>
          </article>
        </div>

        <aside className="domain-side-column">
          <article className="catalog-card domain-side-card">
            <span className="catalog-card-tag">Prerequisites</span>
            <div className="mentor-chip-row">
              {domain.prerequisites?.map((item, index) => (
                <span key={`${item}-${index}`} className="mentor-chip">
                  {item}
                </span>
              ))}
            </div>
          </article>

          <article className="catalog-card domain-side-card">
            <span className="catalog-card-tag">Current trends</span>
            <div className="mentor-chip-row">
              {domain.current_trends?.map((item, index) => (
                <span key={`${item}-${index}`} className="mentor-chip">
                  {item}
                </span>
              ))}
            </div>
          </article>

          <article className="catalog-card domain-side-card">
            <span className="catalog-card-tag">Job roles</span>
            <div className="mentor-chip-row">
              {domain.job_roles?.map((item, index) => (
                <span key={`${item}-${index}`} className="mentor-chip">
                  {item}
                </span>
              ))}
            </div>
          </article>
        </aside>
      </section>
    </main>
  );
};

export default DomainDetails;
