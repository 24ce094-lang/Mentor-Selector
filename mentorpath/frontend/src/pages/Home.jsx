import React, { useEffect } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import '../styles/pages/home.css';

const HomePage = () => {
  const navigate = useNavigate();

  useEffect(() => {
    const animatedElements = document.querySelectorAll('.reveal');
    const timeout = setTimeout(() => {
      animatedElements.forEach((element) => element.classList.add('visible'));
    }, 60);

    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add('visible');
          }
        });
      },
      { threshold: 0.12 }
    );

    animatedElements.forEach((element) => observer.observe(element));

    return () => {
      clearTimeout(timeout);
      observer.disconnect();
    };
  }, []);

  const highlights = [
    { label: 'Verified mentors', value: '2.4k+' },
    { label: 'Institutions covered', value: '35+' },
    { label: 'Average satisfaction', value: '98%' },
  ];

  const mentorPreview = [
    {
      initials: 'RV',
      name: 'Rohan Verma',
      role: 'ML Engineer at Google',
      focus: 'Career transitions and interview prep',
    },
    {
      initials: 'SA',
      name: 'Sneha Agarwal',
      role: 'Product Lead at Microsoft',
      focus: 'Product strategy and portfolio reviews',
    },
    {
      initials: 'KP',
      name: 'Karan Patel',
      role: 'SDE at Amazon',
      focus: 'System design and DSA coaching',
    },
  ];

  const domains = [
    { title: 'Machine Learning', description: 'Research guidance, project reviews, and deployment advice.' },
    { title: 'Product Management', description: 'Roadmapping, product thinking, and case interview prep.' },
    { title: 'Software Engineering', description: 'System design, coding interviews, and growth plans.' },
    { title: 'Data Science', description: 'Analytics, experimentation, and portfolio storytelling.' },
    { title: 'UX Design', description: 'Design critique, process coaching, and hiring prep.' },
    { title: 'Higher Studies', description: 'Graduate school planning, statements, and research alignment.' },
  ];

  const steps = [
    {
      title: 'Choose your path',
      description: 'Start with your target role, domain, or institution and narrow the list in minutes.',
    },
    {
      title: 'Meet the right mentor',
      description: 'Review mentor profiles, expertise, and availability before you book a session.',
    },
    {
      title: 'Act with clarity',
      description: 'Leave each session with concrete next steps, feedback, and a more confident plan.',
    },
  ];

  const institutions = ['IIT Bombay', 'IIT Delhi', 'IIT Madras', 'IIT Kanpur', 'IIT Roorkee', 'BITS Pilani'];

  return (
    <main className="home-shell">
      <div className="home-backdrop" aria-hidden="true">
        <div className="home-orb home-orb-one" />
        <div className="home-orb home-orb-two" />
      </div>

      <header className="home-nav reveal visible">
        <Link to="/" className="home-brand">
          MentorPath
        </Link>
        <nav className="home-nav-links" aria-label="Primary">
          <a href="#why-mentorpath">Why MentorPath</a>
          <a href="#domains">Domains</a>
          <a href="#how-it-works">How it works</a>
        </nav>
        <div className="home-nav-actions">
          <Link to="/login" className="home-link-button">
            Sign in
          </Link>
          <button type="button" className="home-primary-button" onClick={() => navigate('/mentors')}>
            Find mentors
          </button>
        </div>
      </header>

      <section className="home-hero">
        <div className="home-hero-copy">
          <p className="home-eyebrow reveal visible">Professional mentorship platform</p>
          <h1 className="home-title reveal visible">
            Build your next move with guidance from mentors who have already done it.
          </h1>
          <p className="home-description reveal visible">
            MentorPath helps students and early professionals connect with vetted experts for career clarity,
            domain-specific advice, and structured growth plans.
          </p>

          <div className="home-hero-actions reveal visible">
            <button type="button" className="home-primary-button home-primary-button-large" onClick={() => navigate('/mentors')}>
              Browse mentors
            </button>
            <button type="button" className="home-secondary-button" onClick={() => navigate('/domains')}>
              Explore domains
            </button>
          </div>

          <div className="home-stat-row reveal visible">
            {highlights.map((item) => (
              <div key={item.label} className="home-stat-card">
                <strong>{item.value}</strong>
                <span>{item.label}</span>
              </div>
            ))}
          </div>
        </div>

        <div className="home-hero-panel reveal visible">
          <div className="home-panel-header">
            <div>
              <p className="home-panel-label">Today&apos;s mentor availability</p>
              <h2>Recommended matches for growth-focused students</h2>
            </div>
            <span className="home-live-pill">Live</span>
          </div>

          <div className="home-mentor-list">
            {mentorPreview.map((mentor) => (
              <article key={mentor.name} className="home-mentor-card">
                <div className="home-mentor-avatar">{mentor.initials}</div>
                <div className="home-mentor-meta">
                  <h3>{mentor.name}</h3>
                  <p>{mentor.role}</p>
                  <span>{mentor.focus}</span>
                </div>
              </article>
            ))}
          </div>

          <div className="home-panel-footer">
            <div>
              <strong>12k+</strong>
              <span>Sessions completed</span>
            </div>
            <div>
              <strong>4.9/5</strong>
              <span>Average mentor rating</span>
            </div>
          </div>
        </div>
      </section>

      <section className="home-trust reveal" id="why-mentorpath">
        <div className="home-trust-copy">
          <p className="home-section-tag">Why MentorPath</p>
          <h2>Designed to feel credible, focused, and useful from the first click.</h2>
          <p>
            We combine verified mentor profiles, structured discovery, and clean decision-making tools so users
            can move from browsing to booking without friction.
          </p>
        </div>
        <div className="home-trust-grid">
          <div className="home-feature-card">
            <h3>Verified expertise</h3>
            <p>Mentor profiles highlight role, institution, and the kind of guidance they are best at providing.</p>
          </div>
          <div className="home-feature-card">
            <h3>Clear discovery flow</h3>
            <p>Users can move through domains, mentor listings, and supporting resources without feeling lost.</p>
          </div>
          <div className="home-feature-card">
            <h3>Outcome-driven sessions</h3>
            <p>Each interaction is built around practical goals like resumes, interviews, projects, and higher studies.</p>
          </div>
        </div>
      </section>

      <section className="home-domains reveal" id="domains">
        <div className="home-section-head">
          <p className="home-section-tag">Explore domains</p>
          <h2>Support for the careers and skills students actually care about.</h2>
        </div>
        <div className="home-domain-grid">
          {domains.map((domain) => (
            <button
              key={domain.title}
              type="button"
              className="home-domain-card"
              onClick={() => navigate('/domains')}
            >
              <strong>{domain.title}</strong>
              <p>{domain.description}</p>
              <span>View pathways</span>
            </button>
          ))}
        </div>
      </section>

      <section className="home-institutions reveal">
        <p className="home-section-tag home-section-tag-light">Trusted by learners from top institutions</p>
        <div className="home-institution-row">
          {institutions.map((institution) => (
            <span key={institution} className="home-institution-pill">
              {institution}
            </span>
          ))}
        </div>
      </section>

      <section className="home-process reveal" id="how-it-works">
        <div className="home-section-head">
          <p className="home-section-tag">How it works</p>
          <h2>A calmer path from uncertainty to action.</h2>
        </div>
        <div className="home-step-grid">
          {steps.map((step, index) => (
            <article key={step.title} className="home-step-card">
              <span className="home-step-index">0{index + 1}</span>
              <h3>{step.title}</h3>
              <p>{step.description}</p>
            </article>
          ))}
        </div>
      </section>

      <section className="home-cta reveal">
        <div>
          <p className="home-section-tag">Start today</p>
          <h2>Make the platform feel as serious as your goals.</h2>
          <p>
            Browse mentors, compare domains, and move forward with guidance that feels professional from day one.
          </p>
        </div>
        <div className="home-cta-actions">
          <button type="button" className="home-primary-button home-primary-button-large" onClick={() => navigate('/signup')}>
            Create account
          </button>
          <button type="button" className="home-secondary-button home-secondary-button-light" onClick={() => navigate('/courses')}>
            Explore courses
          </button>
        </div>
      </section>
    </main>
  );
};

export default HomePage;
