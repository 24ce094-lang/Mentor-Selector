import React, { useState, useEffect } from 'react';
import { mentorService } from '../services/mentors.js';
import '../styles/pages/mentors.css';

const MentorsPage = () => {
  const [mentors, setMentors] = useState([]);
  const [searchQuery, setSearchQuery] = useState('');
  const [institute, setInstitute] = useState('');
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    fetchMentors();
  }, [searchQuery, institute]);

  const fetchMentors = async () => {
    setLoading(true);
    try {
      const response = await mentorService.searchMentors(searchQuery || null, institute);
      if (response && response.data && response.data.data) {
        setMentors(response.data.data);
      } else if (response && response.data) {
        setMentors(response.data);
      } else {
        setMentors([]);
      }
    } catch (error) {
      console.error('Error fetching mentors:', error);
      // Fallback in case of err
      setMentors([]);
    } finally {
      setLoading(false);
    }
  };
  

  return (
    <main className="mentors-page">
      <h1>Find a Mentor</h1>
      <div className="mentor-filters">
        <input
          type="text"
          placeholder="Search mentors by name, skills, bio..."
          value={searchQuery}
          onChange={(e) => setSearchQuery(e.target.value)}
        />
        <select value={institute} onChange={(e) => setInstitute(e.target.value)}>
          <option value="">All Institutes</option>
          <option value="IIT Bombay">IIT Bombay</option>
          <option value="IIT Gandhinagar">IIT Gandhinagar</option>
          <option value="IIT Roorkee">IIT Roorkee</option>
          <option value="IIT Indore">IIT Indore</option>
          <option value="IIT Kanpur">IIT Kanpur</option>
          <option value="IIT Jammu">IIT Jammu</option>
          <option value="IIT Ropar">IIT Ropar</option>
          <option value="IIT Bhubaneswar">IIT Bhubaneswar</option>
          <option value="IIT ISM Dhanbad">IIT ISM Dhanbad</option>
          <option value="IIT Tirupati">IIT Tirupati</option>
        </select>
      </div>

      {loading ? (
        <div style={{ marginTop: '2rem', textAlign: 'center' }}>Loading mentors...</div>
      ) : (
        <div className="mentor-grid">
          {mentors.length === 0 ? (
            <p>No mentors found matching your search.</p>
          ) : (
            Object.entries(
              mentors.reduce((acc, m) => {
                const key = m.institution || 'Unknown Institute';
                acc[key] = acc[key] || [];
                acc[key].push(m);
                return acc;
              }, {})
            ).map(([inst, list]) => (
              <section key={inst} style={{ marginTop: '1.5rem' }}>
                <h2 style={{ marginBottom: '0.5rem' }}>{inst}</h2>
                {list.map((mentor) => (
                  <div key={mentor._id || mentor.mentor_id || `${mentor.name}-${mentor.profileUrl || mentor.profile_url || inst}`} className="mentor-card" style={{ border: '1px solid #ccc', padding: '1rem', borderRadius: '8px', margin: '1rem 0' }}>
                    {mentor.image && (
                      <div style={{ marginBottom: '0.75rem' }}>
                        <img
                          src={mentor.image}
                          alt={mentor.name || 'Mentor'}
                          style={{ width: '96px', height: '96px', objectFit: 'cover', borderRadius: '10px', border: '1px solid #eee' }}
                          onError={(e) => { e.currentTarget.style.display = 'none'; }}
                        />
                      </div>
                    )}
                    <h3>{mentor.name}</h3>
                    <p><strong>{mentor.designation || 'Mentor'}</strong> at {mentor.institution || 'Unknown Institute'}</p>
                    <p><strong>Domain:</strong> {mentor.domain || 'General'}</p>
                    {mentor.expertise && mentor.expertise.length > 0 && (
                      <p><strong>Expertise:</strong> {mentor.expertise.join(', ')}</p>
                    )}
                    {mentor.email && (
                      <p><strong>Email:</strong> <a href={`mailto:${mentor.email}`}>{mentor.email}</a></p>
                    )}
                    {mentor.bio && <p style={{ fontSize: '0.9rem', color: '#555' }}>{mentor.bio.substring(0, 100)}...</p>}
                    {(mentor.profileUrl || mentor.profile_url) && (
                      <a href={mentor.profileUrl || mentor.profile_url} target="_blank" rel="noreferrer">View Profile</a>
                    )}
                  </div>
                ))}
              </section>
            ))
          )}
        </div>
      )}
    </main>
  );
};

export default MentorsPage;
