import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { domainDiscoveryService } from '../services/domainDiscovery';
import '../styles/pages/domains.css';

const DomainDiscoveryPage = () => {
  const [domains, setDomains] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [searchTerm, setSearchTerm] = useState('');

  useEffect(() => {
    const fetchDomains = async () => {
      try {
        setLoading(true);
        const response = await domainDiscoveryService.getAllDomains();
        setDomains(response.data);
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

  const filteredDomains = domains.filter(domain => 
    domain.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
    domain.description.toLowerCase().includes(searchTerm.toLowerCase())
  );

  return (
    <main className="domain-discovery">
      <header className="discovery-header">
        <h1>Domain Discovery</h1>
        <p>Explore carrer paths, learning roadmaps, and industry trends.</p>
      </header>
      
      <div className="domain-filters">
        <input 
          type="text" 
          placeholder="Search domains (e.g. Data Science, AI)..." 
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
        />
        <select>
          <option>All Industries</option>
          <option>Technology</option>
          <option>Finance</option>
          <option>Healthcare</option>
        </select>
      </div>

      {loading ? (
        <div className="loading-state">
          <p>Loading available domains...</p>
        </div>
      ) : error ? (
        <div className="error-state">
          <p>{error}</p>
        </div>
      ) : (
        <div className="domain-grid">
          {filteredDomains.length > 0 ? (
            filteredDomains.map((domain) => (
              <Link to={`/domains/${domain.name}`} key={domain._id} className="domain-card-link">
                <div className="domain-card">
                  <div className="domain-card-content">
                    <h3>{domain.name}</h3>
                    <p>{domain.description}</p>
                    <div className="card-footer">
                      <span className="view-roadmap">View Roadmap →</span>
                    </div>
                  </div>
                </div>
              </Link>
            ))
          ) : (
            <p className="no-results">No domains found matching your search.</p>
          )}
        </div>
      )}
    </main>
  );
};

export default DomainDiscoveryPage;

