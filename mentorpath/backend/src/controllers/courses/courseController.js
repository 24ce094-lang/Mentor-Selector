export const courseController = {
  getAllCourses: async (req, res) => {
    try {
      res.json({ message: 'Get all courses' });
    } catch (error) {
      res.status(500).json({ error: error.message });
    }
  },

  getCourseById: async (req, res) => {
    try {
      res.json({ message: 'Get course by ID' });
    } catch (error) {
      res.status(500).json({ error: error.message });
    }
  },

  enrollCourse: async (req, res) => {
    try {
      res.json({ message: 'Enroll in course' });
    } catch (error) {
      res.status(500).json({ error: error.message });
    }
  },

  rateCourse: async (req, res) => {
    try {
      res.json({ message: 'Rate course' });
    } catch (error) {
      res.status(500).json({ error: error.message });
    }
  }
};
