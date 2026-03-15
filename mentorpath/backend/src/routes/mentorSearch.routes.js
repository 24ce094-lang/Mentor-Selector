import express from 'express';
import { mentorSearchService } from '../services/search/mentorSearch.service.js';

const router = express.Router();

// GET /api/search/mentors
router.get('/mentors', async (req, res) => {
    try {
        const { q, institute, limit } = req.query;

        // Call the OpenSearch backed service
        const results = await mentorSearchService.searchMentors({ q, institute, limit });

        res.status(200).json({
            success: true,
            count: results.length,
            data: results
        });

    } catch (error) {
        res.status(500).json({
            success: false,
            message: error.message || 'Error occurred during mentor search'
        });
    }
});

export default router;
