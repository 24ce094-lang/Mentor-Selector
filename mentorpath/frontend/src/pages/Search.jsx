import React from 'react';
import { useForm } from '../hooks/useForm';
import '../styles/pages/search.css';

const SearchPage = () => {
  const { values, handleChange, handleSubmit } = useForm(
    { query: '' },
    async (formData) => {
      // Handle search
      console.log('Search:', formData);
    }
  );

  return (
    <main className="search-page">
      <h1>Search MentorPath</h1>
      <div className="search-container">
        <form onSubmit={handleSubmit} className="search-form">
          <input
            type="text"
            name="query"
            value={values.query}
            onChange={handleChange}
            placeholder="Search careers, courses, mentors..."
            className="search-input"
          />
          <button type="submit" className="search-button">
            Search
          </button>
        </form>
      </div>
      <div className="search-results">
        {/* Search results will be rendered here */}
      </div>
    </main>
  );
};

export default SearchPage;
