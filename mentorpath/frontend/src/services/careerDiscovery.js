import api from './api';

export const careerDiscoveryService = {
  getAllCareers: async (filters = {}) => {
    return api.get('/careers', { params: filters });
  },

  getCareerById: async (id) => {
    return api.get(`/careers/${id}`);
  },

  searchCareers: async (query) => {
    return api.get('/careers/search', { params: { q: query } });
  },

  getCareersByIndustry: async (industry) => {
    return api.get(`/careers/industry/${industry}`);
  }
};
