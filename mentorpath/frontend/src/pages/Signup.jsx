import React from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useForm } from '../hooks/useForm';
import { authService } from '../services/auth';
import '../styles/pages/auth.css';

const SignupPage = () => {
  const navigate = useNavigate();
  const [errorMessage, setErrorMessage] = React.useState('');

  const { values, handleChange, handleSubmit, isSubmitting } = useForm(
    { firstName: '', lastName: '', email: '', password: '', confirmPassword: '' },
    async (formData) => {
      try {
        setErrorMessage('');

        if (formData.password !== formData.confirmPassword) {
          setErrorMessage('Passwords do not match.');
          return;
        }

        const response = await authService.register(formData);
        if (response?.data) {
          navigate('/login');
        }
      } catch (error) {
        console.error('Signup failed:', error);
        setErrorMessage(error.response?.data?.message || 'Unable to create your account right now.');
      }
    }
  );

  return (
    <main className="auth-shell">
      <section className="auth-hero-panel">
        <Link to="/" className="auth-brand">
          MentorPath
        </Link>
        <p className="auth-kicker">Create your account</p>
        <h1>Join a cleaner, more focused mentorship experience.</h1>
        <p className="auth-hero-copy">
          Set up your profile to explore domains, connect with mentors, and organize the guidance you need to move forward.
        </p>

        <div className="auth-hero-points">
          <div>
            <strong>Career-ready guidance</strong>
            <span>Connect with mentors for interviews, projects, research, and growth planning.</span>
          </div>
          <div>
            <strong>Useful discovery paths</strong>
            <span>Find relevant domains and experts based on where you want to go next.</span>
          </div>
          <div>
            <strong>Built for confidence</strong>
            <span>Use a simple workspace that feels credible, calm, and easy to trust.</span>
          </div>
        </div>
      </section>

      <section className="auth-form-panel">
        <div className="auth-form-card">
          <p className="auth-form-eyebrow">Get started</p>
          <h2>Create account</h2>
          <p className="auth-form-subtitle">Enter your details to create your MentorPath profile.</p>

          <form onSubmit={handleSubmit} className="auth-form">
            {errorMessage ? <div className="auth-alert">{errorMessage}</div> : null}

            <div className="auth-grid-two">
              <div className="auth-field">
                <label htmlFor="firstName">First name</label>
                <input
                  id="firstName"
                  type="text"
                  name="firstName"
                  value={values.firstName}
                  onChange={handleChange}
                  placeholder="First name"
                  required
                />
              </div>

              <div className="auth-field">
                <label htmlFor="lastName">Last name</label>
                <input
                  id="lastName"
                  type="text"
                  name="lastName"
                  value={values.lastName}
                  onChange={handleChange}
                  placeholder="Last name"
                  required
                />
              </div>
            </div>

            <div className="auth-field">
              <label htmlFor="email">Email address</label>
              <input
                id="email"
                type="email"
                name="email"
                value={values.email}
                onChange={handleChange}
                placeholder="name@company.com"
                required
              />
            </div>

            <div className="auth-grid-two">
              <div className="auth-field">
                <label htmlFor="password">Password</label>
                <input
                  id="password"
                  type="password"
                  name="password"
                  value={values.password}
                  onChange={handleChange}
                  placeholder="Create password"
                  required
                />
              </div>

              <div className="auth-field">
                <label htmlFor="confirmPassword">Confirm password</label>
                <input
                  id="confirmPassword"
                  type="password"
                  name="confirmPassword"
                  value={values.confirmPassword}
                  onChange={handleChange}
                  placeholder="Confirm password"
                  required
                />
              </div>
            </div>

            <button type="submit" className="auth-submit" disabled={isSubmitting}>
              {isSubmitting ? 'Creating account...' : 'Create account'}
            </button>
          </form>

          <p className="auth-footer-text">
            Already have an account? <Link to="/login">Sign in</Link>
          </p>
        </div>
      </section>
    </main>
  );
};

export default SignupPage;
