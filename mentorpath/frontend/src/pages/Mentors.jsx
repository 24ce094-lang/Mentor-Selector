import React, { useEffect, useMemo, useState } from 'react';
import { mentorService } from '../services/mentors.js';
import '../styles/pages/mentors.css';

const instituteOptions = [
  'All institutes',
  'IIT Bombay',
  'IIT Gandhinagar',
  'IIT Roorkee',
  'IIT Indore',
  'IIT Kanpur',
  'IIT Jammu',
  'IIT Ropar',
  'IIT Bhubaneswar',
  'IIT ISM Dhanbad',
  'IIT Tirupati',
];

const buildInitials = (name = 'Mentor') =>
  name
    .split(' ')
    .filter(Boolean)
    .slice(0, 2)
    .map((part) => part[0]?.toUpperCase())
    .join('') || 'MP';

const MentorsPage = () => {
  const [mentors, setMentors] = useState([]);
  const [searchQuery, setSearchQuery] = useState('');
  const [institute, setInstitute] = useState('All institutes');
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    const fetchMentors = async () => {
      setLoading(true);
      try {
        const response = await mentorService.searchMentors(
          searchQuery || null,
          institute === 'All institutes' ? '' : institute
        );

        if (response?.data?.data) {
          setMentors(response.data.data);
        } else if (response?.data) {
          setMentors(response.data);
        } else {
          setMentors([]);
        }
      } catch (error) {
        console.error('Error fetching mentors:', error);
        setMentors([]);
      } finally {
        setLoading(false);
      }
    };

    fetchMentors();
  }, [searchQuery, institute]);

  const mentorCountLabel = useMemo(() => `${mentors.length} mentor${mentors.length === 1 ? '' : 's'}`, [mentors.length]);

  return (
    <main className="catalog-page catalog-page-mentors">
      <section className="catalog-hero">
        <div className="catalog-hero-copy">
          <p className="catalog-eyebrow">Mentor directory</p>
          <h1>Find experts with the right background, focus area, and credibility.</h1>
          <p>
            Search by name, skill, or bio and narrow results by institute to discover mentors who match your goals.
          </p>
        </div>

        <div className="catalog-hero-panel">
          <span className="catalog-panel-label">Directory snapshot</span>
          <div className="mentor-metric-stack">
            <div>
              <strong>{mentorCountLabel}</strong>
              <span>Matching the current filters</span>
            </div>
            <div>
              <strong>{institute === 'All institutes' ? '10+' : institute}</strong>
              <span>{institute === 'All institutes' ? 'Institute sources available' : 'Current institute filter'}</span>
            </div>
          </div>
        </div>
      </section>

      <section className="catalog-filter-bar">
        <div className="catalog-input-group">
          <label htmlFor="mentorSearch">Search mentors</label>
          <input
            id="mentorSearch"
            type="text"
            placeholder="Name, expertise, role, bio..."
            value={searchQuery}
            onChange={(event) => setSearchQuery(event.target.value)}
          />
        </div>

        <div className="catalog-input-group catalog-input-group-compact">
          <label htmlFor="mentorInstitute">Institute</label>
          <select id="mentorInstitute" value={institute} onChange={(event) => setInstitute(event.target.value)}>
            {instituteOptions.map((item) => (
              <option key={item} value={item}>
                {item}
              </option>
            ))}
          </select>
        </div>
      </section>

      {loading ? (
        <section className="catalog-state-card">
          <h2>Loading mentors</h2>
          <p>We’re preparing the mentor directory for you.</p>
        </section>
      ) : mentors.length === 0 ? (
        <section className="catalog-state-card">
          <h2>No mentors found</h2>
          <p>Try a broader search term or switch the institute filter to see more matches.</p>
        </section>
      ) : (
        <section className="mentor-grid">
          {mentors.map((mentor) => (
            <article
              key={mentor._id || mentor.mentor_id || `${mentor.name}-${mentor.profileUrl || mentor.profile_url || mentor.email}`}
              className="mentor-directory-card"
            >
              <div className="mentor-card-top">
                {mentor.image ? (
                  <img
                    src={mentor.image}
                    alt={mentor.name || 'Mentor'}
                    className="mentor-directory-image"
                    onError={(event) => {
                      event.currentTarget.style.display = 'none';
                    }}
                  />
                ) : (
                  <div className="mentor-directory-avatar">{buildInitials(mentor.name)}</div>
                )}

                <div className="mentor-directory-meta">
                  <span className="mentor-directory-badge">{mentor.domain || 'General guidance'}</span>
                  <h2>{mentor.name}</h2>
                  <p>{mentor.designation || 'Mentor'}</p>
                </div>
              </div>

              <div className="mentor-directory-details">
                <span>{mentor.institution || 'Institution not listed'}</span>
                {mentor.email ? <span>{mentor.email}</span> : <span>Contact details on profile</span>}
              </div>

              {mentor.expertise?.length ? (
                <div className="mentor-chip-row">
                  {mentor.expertise.slice(0, 4).map((item) => (
                    <span key={item} className="mentor-chip">
                      {item}
                    </span>
                  ))}
                </div>
              ) : null}

              <p className="mentor-directory-bio">
                {mentor.bio
                  ? `${mentor.bio.slice(0, 160)}${mentor.bio.length > 160 ? '...' : ''}`
                  : 'Profile details are available to help you assess background, focus area, and fit.'}
              </p>

              <div className="mentor-directory-footer">
                {(mentor.profileUrl || mentor.profile_url) ? (
                  <a href={mentor.profileUrl || mentor.profile_url} target="_blank" rel="noreferrer">
                    View profile
                  </a>
                ) : (
                  <span>Profile available soon</span>
                )}
              </div>
            </article>
          ))}
        </section>
      )}
    </main>
  );
};

export default MentorsPage;
