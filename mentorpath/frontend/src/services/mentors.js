import api from './api';

export const mentorService = {
  getAllMentors: async (filters = {}) => {
    return api.get('/mentors', { params: filters });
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
