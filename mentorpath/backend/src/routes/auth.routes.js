import express from 'express';
import { authController } from '../controllers/auth/authController.js';
import { validateLogin, validateRegister, validationMiddleware } from '../middlewares/validation.js';

const router = express.Router();

router.post('/register', validateRegister, validationMiddleware, authController.register);
router.post('/login', validateLogin, validationMiddleware, authController.login);
router.post('/logout', authController.logout);

export default router;
