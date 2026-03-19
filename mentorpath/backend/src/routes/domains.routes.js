import express from 'express';
import { domainController } from '../controllers/domains/domainController.js';

const router = express.Router();

router.get('/', domainController.getAllDomains);
router.get('/search', domainController.searchDomains);
router.get('/:name', domainController.getDomainByName);

export default router;

