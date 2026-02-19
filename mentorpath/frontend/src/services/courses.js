import api from './api';

export const courseService = {
  getAllCourses: async (filters = {}) => {
    return api.get('/courses', { params: filters });
  },

  getCourseById: async (id) => {
    return api.get(`/courses/${id}`);
  },

  enrollInCourse: async (courseId) => {
    return api.post(`/courses/${courseId}/enroll`);
  },

  rateCourse: async (courseId, rating, comment) => {
    return api.post(`/courses/${courseId}/rate`, { rating, comment });
  }
};
