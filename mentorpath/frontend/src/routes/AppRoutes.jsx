import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate, useLocation } from 'react-router-dom';
import Home from '../pages/Home';
import Dashboard from '../pages/Dashboard';
import DomainDiscovery from '../pages/DomainDiscovery';
import Courses from '../pages/Courses';
import Mentors from '../pages/Mentors';
import Certifications from '../pages/Certifications';
import Search from '../pages/Search';
import Profile from '../pages/Profile';
import Login from '../pages/Login';
import Signup from '../pages/Signup';
import DomainDetails from '../pages/DomainDetails';
import Header from '../components/common/Header';
import Footer from '../components/common/Footer';

const AppLayout = ({ user, onLogout }) => {
  const location = useLocation();
  const hideShellRoutes = ['/', '/login', '/signup'];
  const hideShell = hideShellRoutes.includes(location.pathname);

  return (
    <>
      {!hideShell ? <Header user={user} onLogout={onLogout} /> : null}
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/login" element={<Login />} />
        <Route path="/signup" element={<Signup />} />
        <Route path="/dashboard" element={<Dashboard />} />
        <Route path="/domains" element={<DomainDiscovery />} />
        <Route path="/domains/:name" element={<DomainDetails />} />
        <Route path="/courses" element={<Courses />} />
        <Route path="/mentors" element={<Mentors />} />
        <Route path="/certifications" element={<Certifications />} />
        <Route path="/search" element={<Search />} />
        <Route path="/profile" element={<Profile />} />
        <Route path="*" element={<Navigate to="/" />} />
      </Routes>
      {!hideShell ? <Footer /> : null}
    </>
  );
};

const AppRoutes = ({ user, onLogout }) => {
  return (
    <Router>
      <AppLayout user={user} onLogout={onLogout} />
    </Router>
  );
};

export default AppRoutes;
