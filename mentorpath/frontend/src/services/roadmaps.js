import api from './api';

export const roadmapService = {
  getAllRoadmaps: async (filters = {}) => {
    return api.get('/roadmaps', { params: filters });
  },

  getRoadmapById: async (id) => {
    return api.get(`/roadmaps/${id}`);
  },

  enrollInRoadmap: async (roadmapId) => {
    return api.post(`/roadmaps/${roadmapId}/enroll`);
  },

  getRoadmapsByCareer: async (careerId) => {
    return api.get(`/roadmaps/career/${careerId}`);
  }
};
