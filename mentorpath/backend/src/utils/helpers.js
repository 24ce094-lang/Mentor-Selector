import jwt from 'jsonwebtoken';

export const generateToken = (userId) => {
  return jwt.sign({ userId }, process.env.JWT_SECRET, { expiresIn: '7d' });
};

export const hashPassword = async (password) => {
  // Password hashing
};

export const comparePassword = async (password, hash) => {
  // Password comparison
};

export const validateEmail = (email) => {
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  return emailRegex.test(email);
};

export const formatResponse = (statusCode, message, data = null) => {
  return {
    statusCode,
    message,
    data,
    timestamp: new Date().toISOString()
  };
};
