import React from 'react';
import { useForm } from '../hooks/useForm';
import '../styles/pages/search.css';

const suggestedSearches = ['Machine learning mentors', 'Cloud certifications', 'Product management roadmap'];

const SearchPage = () => {
  const { values, handleChange, handleSubmit } = useForm(
    { query: '' },
    async (formData) => {
      console.log('Search:', formData);
    }
  );

  return (
    <main className="catalog-page">
      <section className="catalog-hero">
        <div className="catalog-hero-copy">
          <p className="catalog-eyebrow">Search</p>
          <h1>Search across mentors, domains, courses, and credentials from one focused workspace.</h1>
          <p>
            This page now follows the same professional pattern as the rest of the platform so users can search without friction.
          </p>
        </div>

        <div className="catalog-hero-panel">
          <span className="catalog-panel-label">Suggested searches</span>
          <ul className="catalog-check-list">
            {suggestedSearches.map((item) => (
              <li key={item}>{item}</li>
            ))}
          </ul>
        </div>
      </section>

      <section className="catalog-filter-bar search-page-panel">
        <form onSubmit={handleSubmit} className="search-form search-form-upgraded">
          <div className="catalog-input-group">
            <label htmlFor="globalSearch">Search MentorPath</label>
            <input
              id="globalSearch"
              type="text"
              name="query"
              value={values.query}
              onChange={handleChange}
              placeholder="Search careers, courses, mentors..."
              className="search-input"
            />
          </div>
          <button type="submit" className="search-button">
            Search
          </button>
        </form>
      </section>

      <section className="catalog-state-card">
        <h2>Results will appear here</h2>
        <p>Wire this page to the search API when you’re ready, and the design will already match the rest of the app.</p>
      </section>
    </main>
  );
};

export default SearchPage;
