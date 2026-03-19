import api from './api';

export const domainDiscoveryService = {
  getAllDomains: async (filters = {}) => {
    return api.get('/domains', { params: filters });
  },

  getDomainById: async (id) => {
    return api.get(`/domains/${id}`);
  },

  getDomainByName: async (name) => {
    return api.get(`/domains/${name}`);
  },

  searchDomains: async (query) => {
    return api.get('/domains/search', { params: { q: query } });
  },

  getDomainsByIndustry: async (industry) => {
    return api.get(`/domains/industry/${industry}`);
  }
};
