import api from './api';

export const searchService = {
  globalSearch: async (query, filters = {}) => {
    return api.get('/search', { params: { q: query, ...filters } });
  },

  advancedSearch: async (criteria) => {
    return api.post('/search/advanced', criteria);
  },

  getAutocomplete: async (query) => {
    return api.get('/search/autocomplete', { params: { q: query } });
  }
};
