export const roadmapController = {
  getAllRoadmaps: async (req, res) => {
    try {
      res.json({ message: 'Get all roadmaps' });
    } catch (error) {
      res.status(500).json({ error: error.message });
    }
  },

  getRoadmapById: async (req, res) => {
    try {
      res.json({ message: 'Get roadmap by ID' });
    } catch (error) {
      res.status(500).json({ error: error.message });
    }
  },

  enrollUser: async (req, res) => {
    try {
      res.json({ message: 'Enroll user in roadmap' });
    } catch (error) {
      res.status(500).json({ error: error.message });
    }
  },

  getRoadmapsByCareer: async (req, res) => {
    try {
      res.json({ message: 'Get roadmaps by career' });
    } catch (error) {
      res.status(500).json({ error: error.message });
    }
  }
};
