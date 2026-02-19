export const constants = {
  API_BASE_URL: import.meta.env.VITE_API_BASE_URL || 'http://localhost:5000/api',
  USER_ROLES: {
    STUDENT: 'student',
    MENTOR: 'mentor',
    ADMIN: 'admin'
  },
  DIFFICULTY_LEVELS: {
    BEGINNER: 'beginner',
    INTERMEDIATE: 'intermediate',
    ADVANCED: 'advanced'
  },
  COURSE_STATUS: {
    ENROLLED: 'enrolled',
    COMPLETED: 'completed',
    IN_PROGRESS: 'in_progress'
  }
};

export const messages = {
  SUCCESS: 'Operation successful',
  ERROR: 'An error occurred',
  LOADING: 'Loading...',
  NO_DATA: 'No data available'
};
