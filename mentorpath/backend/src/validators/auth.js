import { body } from 'express-validator';

export const authValidators = {
  register: [
    body('firstName').trim().notEmpty(),
    body('lastName').trim().notEmpty(),
    body('email').isEmail().normalizeEmail(),
    body('password').isLength({ min: 8 })
  ],
  login: [
    body('email').isEmail().normalizeEmail(),
    body('password').notEmpty()
  ],
  forgotPassword: [
    body('email').isEmail().normalizeEmail()
  ]
};

export const courseValidators = {
  enroll: [
    body('courseId').notEmpty()
  ],
  rate: [
    body('rating').isInt({ min: 1, max: 5 }),
    body('comment').optional().trim()
  ]
};
