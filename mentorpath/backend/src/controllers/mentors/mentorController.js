export const mentorController = {
  getAllMentors: async (req, res) => {
    try {
      res.json({ message: 'Get all mentors' });
    } catch (error) {
      res.status(500).json({ error: error.message });
    }
  },

  getMentorById: async (req, res) => {
    try {
      res.json({ message: 'Get mentor by ID' });
    } catch (error) {
      res.status(500).json({ error: error.message });
    }
  },

  requestMentor: async (req, res) => {
    try {
      res.json({ message: 'Request mentor' });
    } catch (error) {
      res.status(500).json({ error: error.message });
    }
  },

  rateMentor: async (req, res) => {
    try {
      res.json({ message: 'Rate mentor' });
    } catch (error) {
      res.status(500).json({ error: error.message });
    }
  }
};
