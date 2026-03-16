import User from '../../models/User.js';
import { generateToken } from '../../utils/helpers.js';

export const authController = {

  // 🔐 REGISTER
  register: async (req, res) => {
    try {
      const { firstName, lastName, email, password, role } = req.body;

      // Check if user already exists
      const existingUser = await User.findOne({ email });
      if (existingUser) {
        return res.status(400).json({ message: 'User already exists' });
      }

      // Create new user
      const user = new User({
        firstName,
        lastName,
        email,
        password,
        role: role || 'student'
      });

      await user.save();

      // Generate token
      const token = generateToken(user._id);

      res.status(201).json({
        message: 'User registered successfully',
        token,
        user: {
          id: user._id,
          firstName: user.firstName,
          lastName: user.lastName,
          email: user.email,
          role: user.role
        }
      });
    } catch (error) {
      res.status(500).json({ error: error.message })
    }
  },

  // 🔐 LOGIN
  login: async (req, res) => {
    try {
      const { email, password } = req.body;

      // Find user by email
      const user = await User.findOne({ email });
      if (!user) {
        return res.status(401).json({ message: 'Invalid credentials' });
      }

      // Check password
      const isPasswordValid = await user.comparePassword(password);
      if (!isPasswordValid) {
        return res.status(401).json({ message: 'Invalid credentials' });
      }

      // Generate token
      const token = generateToken(user._id);

      res.json({
        message: 'Login successful',
        token,
        user: {
          id: user._id,
          firstName: user.firstName,
          lastName: user.lastName,
          email: user.email,
          role: user.role
        }
      });
    } catch (error) {
      res.status(500).json({ error: error.message })
    }
  },

  // 🔐 LOGOUT (JWT is stateless)
  logout: async (req, res) => {
    try {
      res.json({ message: 'Logout successful' });
    } catch (error) {
      res.status(500).json({ error: error.message })
    }
  },

  // 🔐 FORGOT PASSWORD (Basic version)
  forgotPassword: async (req, res) => {
    try {
      const { email } = req.body

      const user = await User.findOne({ email })
      if (!user) {
        return res.status(404).json({ message: 'User not found' })
      }

      // Later we can generate reset token here
      res.json({ message: 'Password reset link would be sent (implement email service)' })

    } catch (error) {
      res.status(500).json({ error: error.message })
    }
  }
}