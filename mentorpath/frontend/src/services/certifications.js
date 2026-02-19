import api from './api';

export const certificationService = {
  getAllCertifications: async (filters = {}) => {
    return api.get('/certifications', { params: filters });
  },

  getCertificationById: async (id) => {
    return api.get(`/certifications/${id}`);
  },

  earnCertification: async (certificationId) => {
    return api.post(`/certifications/${certificationId}/earn`);
  },

  getCertificationsByProvider: async (provider) => {
    return api.get(`/certifications/provider/${provider}`);
  }
};
