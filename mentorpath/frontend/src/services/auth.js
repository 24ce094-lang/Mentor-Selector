import api from './api';

export const authService = {
  register: async (userData) => {
    return api.post('/auth/register', userData);
  },

  login: async (email, password) => {
    return api.post('/auth/login', { email, password });
  },

  logout: async () => {
    localStorage.removeItem('token');
    return api.post('/auth/logout');
  },

  forgotPassword: async (email) => {
    return api.post('/auth/forgot-password', { email });
  },

  resetPassword: async (token, password) => {
    return api.post('/auth/reset-password', { token, password });
  }
};
