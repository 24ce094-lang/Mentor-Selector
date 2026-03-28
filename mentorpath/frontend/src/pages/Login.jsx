import React from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useForm } from '../hooks/useForm';
import { authService } from '../services/auth';
import '../styles/pages/auth.css';

const LoginPage = () => {
  const navigate = useNavigate();
  const [errorMessage, setErrorMessage] = React.useState('');

  const { values, handleChange, handleSubmit, isSubmitting } = useForm(
    { email: '', password: '' },
    async (formData) => {
      try {
        setErrorMessage('');
        const response = await authService.login(formData.email, formData.password);

        if (response?.data?.token) {
          localStorage.setItem('token', response.data.token);
          navigate('/');
        }
      } catch (error) {
        console.error('Login failed:', error);
        setErrorMessage(error.response?.data?.message || 'Unable to sign in. Please check your credentials.');
      }
    }
  );

  return (
    <main className="auth-shell">
      <section className="auth-hero-panel">
        <Link to="/" className="auth-brand">
          MentorPath
        </Link>
        <p className="auth-kicker">Mentorship platform</p>
        <h1>Sign in to continue building your next career step.</h1>
        <p className="auth-hero-copy">
          Access mentor discovery, domain guidance, and personalized recommendations in one focused workspace.
        </p>

        <div className="auth-hero-points">
          <div>
            <strong>Verified mentors</strong>
            <span>Profiles built around real expertise and clear outcomes.</span>
          </div>
          <div>
            <strong>Structured discovery</strong>
            <span>Find mentors, domains, and resources without visual clutter.</span>
          </div>
          <div>
            <strong>Career momentum</strong>
            <span>Move from uncertainty to a concrete action plan.</span>
          </div>
        </div>
      </section>

      <section className="auth-form-panel">
        <div className="auth-form-card">
          <p className="auth-form-eyebrow">Welcome back</p>
          <h2>Sign in</h2>
          <p className="auth-form-subtitle">Use your email and password to access your MentorPath account.</p>

          <form onSubmit={handleSubmit} className="auth-form">
            {errorMessage ? <div className="auth-alert">{errorMessage}</div> : null}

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

            <div className="auth-field">
              <div className="auth-label-row">
                <label htmlFor="password">Password</label>
                <a href="/" className="auth-inline-link">
                  Forgot password?
                </a>
              </div>
              <input
                id="password"
                type="password"
                name="password"
                value={values.password}
                onChange={handleChange}
                placeholder="Enter your password"
                required
              />
            </div>

            <button type="submit" className="auth-submit" disabled={isSubmitting}>
              {isSubmitting ? 'Signing in...' : 'Sign in'}
            </button>
          </form>

          <p className="auth-footer-text">
            New to MentorPath? <Link to="/signup">Create an account</Link>
          </p>
        </div>
      </section>
    </main>
  );
};

export default LoginPage;
