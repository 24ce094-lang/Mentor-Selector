import React from 'react';
import { useNavigate } from 'react-router-dom';
import { useForm } from '../hooks/useForm';
import { authService } from '../services/auth';
import '../styles/pages/auth.css';

const SignupPage = () => {
  const navigate = useNavigate();

  const { values, handleChange, handleSubmit, isSubmitting } = useForm(
    { firstName: '', lastName: '', email: '', password: '', confirmPassword: '' },
    async (formData) => {
      try {
        if (formData.password !== formData.confirmPassword) {
          alert('Passwords do not match');
          return;
        }
        const response = await authService.register(formData);
        if (response && response.data) {
          navigate('/login');
        }
      } catch (error) {

        console.error('Signup failed:', error);
        alert(error.response?.data?.message || 'Signup failed');

        if (error.response && error.response.data.message) {
          alert(error.response.data.message);
        } else {
          alert("Signup failed");
        }

      }


    }
  );

  return (
    <main className="auth-page">
      <div className="auth-container">
        <h1>Sign Up</h1>
        <form onSubmit={handleSubmit} className="auth-form">
          <input
            type="text"
            name="firstName"
            value={values.firstName}
            onChange={handleChange}
            placeholder="First Name"
            required
          />
          <input
            type="text"
            name="lastName"
            value={values.lastName}
            onChange={handleChange}
            placeholder="Last Name"
            required
          />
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
          <input
            type="password"
            name="confirmPassword"
            value={values.confirmPassword}
            onChange={handleChange}
            placeholder="Confirm Password"
            required
          />
          <button type="submit" disabled={isSubmitting}>
            {isSubmitting ? 'Creating account...' : 'Sign Up'}
          </button>
        </form>
        <p>Already have an account? <a href="/login">Login</a></p>
      </div>
    </main>
  );
};

export default SignupPage;
