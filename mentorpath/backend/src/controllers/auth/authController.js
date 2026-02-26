import jwt from 'jsonwebtoken'
import bcrypt from 'bcryptjs'
import User from '../../models/User.js'

const generateToken = (user) => {
  return jwt.sign(
    { id: user._id, role: user.role },
    process.env.JWT_SECRET,
    { expiresIn: '7d' }
  )
}

export const authController = {

  // 🔐 REGISTER
  register: async (req, res) => {
    try {
      const { firstName, lastName, email, password, role } = req.body

      const existingUser = await User.findOne({ email })
      if (existingUser) {
        return res.status(400).json({ message: 'User already exists' })
      }



      const user = await User.create({
        firstName,
        lastName,
        email,
        password,
        role
      })

      const token = generateToken(user)

      res.status(201).json({
        message: 'User registered successfully',
        token,
        user
      })

    } catch (error) {
      res.status(500).json({ error: error.message })
    }
  },

  // 🔐 LOGIN
  login: async (req, res) => {
    try {
      const { email, password } = req.body

      const user = await User.findOne({ email })
      if (!user) {
        return res.status(400).json({ message: 'Invalid credentials' })
      }

      const isMatch = await bcrypt.compare(password, user.password)
      if (!isMatch) {
        return res.status(400).json({ message: 'Invalid credentials' })
      }

      if (!user.isActive) {
        return res.status(403).json({ message: 'Account is deactivated' })
      }

      const token = generateToken(user)

      res.json({
        message: 'Login successful',
        token,
        user
      })

    } catch (error) {
      res.status(500).json({ error: error.message })
    }
  },

  // 🔐 LOGOUT (JWT is stateless)
  logout: async (req, res) => {
    try {
      res.json({ message: 'Logout successful (delete token on frontend)' })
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