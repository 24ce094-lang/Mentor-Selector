import express from 'express';

const router = express.Router();

router.get('/', (req, res) => res.json({ message: 'Get all certifications' }));
router.get('/search', (req, res) => res.json({ message: 'Search certifications' }));

export default router;
