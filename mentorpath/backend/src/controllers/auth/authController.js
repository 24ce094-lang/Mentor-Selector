export const authController = {

  // 🔐 REGISTER
  register: async (req, res) => {
    try {
      res.json({ message: 'Register endpoint' });
    } catch (error) {
      res.status(500).json({ error: error.message })
    }
  },

  // 🔐 LOGIN
  login: async (req, res) => {
    try {
      res.json({ message: 'Login endpoint' });
    } catch (error) {
      res.status(500).json({ error: error.message })
    }
  },

  // 🔐 LOGOUT (JWT is stateless)
  logout: async (req, res) => {
    try {
      res.json({ message: 'Logout endpoint' });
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