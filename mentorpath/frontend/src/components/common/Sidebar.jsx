import React from 'react';
import '../../../styles/components/sidebar.css';

const Sidebar = () => {
  return (
    <aside className="sidebar">
      <nav className="sidebar-nav">
        <ul>
          <li><a href="/dashboard" className="nav-item">Dashboard</a></li>
          <li><a href="/profile" className="nav-item">My Profile</a></li>
          <li><a href="/my-courses" className="nav-item">My Courses</a></li>
          <li><a href="/my-mentors" className="nav-item">My Mentors</a></li>
          <li><a href="/certificates" className="nav-item">My Certificates</a></li>
          <li><a href="/progress" className="nav-item">Progress</a></li>
          <li><a href="/settings" className="nav-item">Settings</a></li>
        </ul>
      </nav>
    </aside>
  );
};

export default Sidebar;
