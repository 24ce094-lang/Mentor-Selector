import { Domain } from '../../models/Domain.js';

export const domainController = {
  // Get all domains
  getAllDomains: async (req, res) => {
    try {
      const domains = await Domain.find().sort({ name: 1 });
      res.status(200).json(domains);
    } catch (error) {
      console.error('Error fetching domains:', error);
      res.status(500).json({ 
        success: false, 
        message: 'Server Error: Failed to fetch domains',
        error: error.message 
      });
    }
  },

  // Get single domain by name
  getDomainByName: async (req, res) => {
    try {
      const { name } = req.params;
      const domain = await Domain.findOne({ name: { $regex: new RegExp(`^${name}$`, 'i') } });
      
      if (!domain) {
        return res.status(404).json({ 
          success: false, 
          message: `Domain '${name}' not found` 
        });
      }
      
      res.status(200).json(domain);
    } catch (error) {
      console.error(`Error fetching domain ${req.params.name}:`, error);
      res.status(500).json({ 
        success: false, 
        message: 'Server Error: Failed to fetch domain details',
        error: error.message 
      });
    }
  },

  // Search domains (existing placeholder, kept for compatibility)
  searchDomains: async (req, res) => {
    try {
      const { query } = req.query;
      const domains = await Domain.find({
        $or: [
          { name: { $regex: query, $options: 'i' } },
          { description: { $regex: query, $options: 'i' } }
        ]
      });
      res.status(200).json(domains);
    } catch (error) {
      res.status(500).json({ error: error.message });
    }
  }
};

