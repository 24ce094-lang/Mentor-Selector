import express from 'express';

const router = express.Router();

router.get('/', (req, res) => res.json({ message: 'Get all courses' }));
router.get('/search', (req, res) => res.json({ message: 'Search courses' }));
router.get('/domain/:domain', (req, res) => res.json({ message: `Get courses for domain ${req.params.domain}` }));

export default router;
