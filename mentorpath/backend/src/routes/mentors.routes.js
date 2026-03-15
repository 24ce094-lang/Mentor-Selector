import express from 'express';
import { mentorController } from '../controllers/mentors/mentorController.js';

const router = express.Router();

router.get('/', mentorController.getAllMentors);
router.get('/:id', mentorController.getMentorById);
router.post('/admin/reindex', mentorController.reindexMentors);

export default router;
