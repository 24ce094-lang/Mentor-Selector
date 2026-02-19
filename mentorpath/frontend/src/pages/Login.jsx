import React from 'react';
import { useForm } from '../hooks/useForm';
import { authService } from '../services/auth';
import '../styles/pages/auth.css';

const LoginPage = () => {
  const { values, handleChange, handleSubmit, isSubmitting } = useForm(
    { email: '', password: '' },
    async (formData) => {
      try {
        const response = await authService.login(formData.email, formData.password);
        localStorage.setItem('token', response.data.token);
        window.location.href = '/dashboard';
      } catch (error) {
        console.error('Login failed:', error);
      }
    }
  );

  return (
    <main className="auth-page">
      <div className="auth-container">
        <h1>Login</h1>
        <form onSubmit={handleSubmit} className="auth-form">
          <input
            type="email"
            name="email"
            value={values.email}
            onChange={handleChange}
            placeholder="Email"
            required
          />
          <input
            type="password"
            name="password"
            value={values.password}
            onChange={handleChange}
            placeholder="Password"
            required
          />
          <button type="submit" disabled={isSubmitting}>
            {isSubmitting ? 'Logging in...' : 'Login'}
          </button>
        </form>
        <p>Do not have an account? <a href="/signup">Sign up</a></p>
      </div>
    </main>
  );
};

export default LoginPage;
