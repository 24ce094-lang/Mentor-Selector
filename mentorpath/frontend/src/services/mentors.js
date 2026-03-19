import api from './api';

export const mentorService = {
  getAllMentors: async (filters = {}) => {
    return api.get('/mentors', { params: filters });
  },

  searchMentors: async (q = null, institute = null, limit = 1000) => {
    // Falls back to MongoDB if query is completely empty to simulate regular fetch behavior
    if (!q && !institute) {
      return api.get('/mentors', { params: { limit } });
    }
    // Call OpenSearch-backed routing on the backend
    return api.get('/search/mentors', { params: { q, institute, limit } });
  },

  getMentorById: async (id) => {
    return api.get(`/mentors/${id}`);
  },

  requestMentor: async (mentorId) => {
    return api.post(`/mentors/${mentorId}/request`);
  },

  rateMentor: async (mentorId, rating, comment) => {
    return api.post(`/mentors/${mentorId}/rate`, { rating, comment });
  }
};
