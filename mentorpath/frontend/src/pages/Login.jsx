import React from 'react';
import { useNavigate } from 'react-router-dom';
import { useForm } from '../hooks/useForm';
import { authService } from '../services/auth';
import '../styles/pages/auth.css';

const LoginPage = () => {
  const navigate = useNavigate();

  const { values, handleChange, handleSubmit, isSubmitting } = useForm(
    { email: '', password: '' },
    async (formData) => {
      try {
        const response = await authService.login(formData.email, formData.password);
        if (response && response.data && response.data.token) {
          localStorage.setItem('token', response.data.token);
          navigate('/');
        }
      } catch (error) {
        console.error('Login failed:', error);
        alert(error.response?.data?.message || 'Login failed');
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
