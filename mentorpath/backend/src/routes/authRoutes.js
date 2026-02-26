import express from 'express'
import { authController } from '../controllers/auth/authController.js'

const router = express.Router()

router.post('/register', authController.register)
router.post('/login', authController.login)
router.post('/logout', authController.logout)
router.post('/forgot-password', authController.forgotPassword)

export default router