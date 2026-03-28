import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { domainDiscoveryService } from '../services/domainDiscovery';
import '../styles/pages/domains.css';

const industries = ['All industries', 'Technology', 'Finance', 'Healthcare', 'Research'];

const DomainDiscoveryPage = () => {
  const [domains, setDomains] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [searchTerm, setSearchTerm] = useState('');
  const [industry, setIndustry] = useState('All industries');

  useEffect(() => {
    const fetchDomains = async () => {
      try {
        setLoading(true);
        const response = await domainDiscoveryService.getAllDomains();
        setDomains(response.data || []);
        setError(null);
      } catch (err) {
        console.error('Error fetching domains:', err);
        setError('Failed to load domains. Please try again later.');
      } finally {
        setLoading(false);
      }
    };

    fetchDomains();
  }, []);

  const filteredDomains = domains.filter((domain) => {
    const matchesSearch =
      domain.name?.toLowerCase().includes(searchTerm.toLowerCase()) ||
      domain.description?.toLowerCase().includes(searchTerm.toLowerCase());

    const haystack = `${domain.name || ''} ${domain.description || ''}`.toLowerCase();
    const matchesIndustry =
      industry === 'All industries' || haystack.includes(industry.toLowerCase());

    return matchesSearch && matchesIndustry;
  });

  return (
    <main className="catalog-page catalog-page-domains">
      <section className="catalog-hero">
        <div className="catalog-hero-copy">
          <p className="catalog-eyebrow">Domain discovery</p>
          <h1>Explore focused career paths with a cleaner decision-making flow.</h1>
          <p>
            Browse domains, compare learning directions, and understand where each path can lead before you commit your time.
          </p>
        </div>

        <div className="catalog-hero-panel">
          <span className="catalog-panel-label">What this page helps with</span>
          <ul className="catalog-check-list">
            <li>Compare domain descriptions quickly</li>
            <li>Search by interest area or keyword</li>
            <li>Jump into a roadmap for deeper exploration</li>
          </ul>
        </div>
      </section>

      <section className="catalog-filter-bar">
        <div className="catalog-input-group">
          <label htmlFor="domainSearch">Search domains</label>
          <input
            id="domainSearch"
            type="text"
            placeholder="Data science, AI, cloud, product..."
            value={searchTerm}
            onChange={(event) => setSearchTerm(event.target.value)}
          />
        </div>

        <div className="catalog-input-group catalog-input-group-compact">
          <label htmlFor="industryFilter">Industry</label>
          <select id="industryFilter" value={industry} onChange={(event) => setIndustry(event.target.value)}>
            {industries.map((item) => (
              <option key={item} value={item}>
                {item}
              </option>
            ))}
          </select>
        </div>
      </section>

      {loading ? (
        <section className="catalog-state-card">
          <h2>Loading domains</h2>
          <p>We’re pulling the latest domain list for you.</p>
        </section>
      ) : error ? (
        <section className="catalog-state-card catalog-state-card-error">
          <h2>Something went wrong</h2>
          <p>{error}</p>
        </section>
      ) : filteredDomains.length > 0 ? (
        <section className="catalog-grid">
          {filteredDomains.map((domain) => (
            <Link to={`/domains/${domain.name}`} key={domain._id} className="catalog-card-link">
              <article className="catalog-card">
                <span className="catalog-card-tag">Roadmap</span>
                <h3>{domain.name}</h3>
                <p>{domain.description}</p>
                <div className="catalog-card-footer">
                  <span>{domain.skills?.length ? `${domain.skills.length} skill areas` : 'Explore details'}</span>
                  <strong>View roadmap</strong>
                </div>
              </article>
            </Link>
          ))}
        </section>
      ) : (
        <section className="catalog-state-card">
          <h2>No matching domains</h2>
          <p>Try a different keyword or clear the filter to see more options.</p>
        </section>
      )}
    </main>
  );
};

export default DomainDiscoveryPage;
