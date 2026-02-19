import { body, validationResult } from 'express-validator';

export const validationMiddleware = (req, res, next) => {
  const errors = validationResult(req);
  if (!errors.isEmpty()) {
    return res.status(400).json({ errors: errors.array() });
  }
  next();
};

export const validateAuth = [
  body('email').isEmail().normalizeEmail(),
  body('password').isLength({ min: 6 })
];

export const validateCourse = [
  body('title').notEmpty().trim(),
  body('description').optional().trim()
];
