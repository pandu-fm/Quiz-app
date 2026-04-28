import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Dashboard from './components/Dashboard';
import Practice from './components/Practice';
import Results from './components/Results';
import AdminDashboard from './components/AdminDashboard';
import { Link } from 'react-router-dom';
import './App.css';

function App() {
  return (
    <Router>
      <div className="App">
        <header className="app-header">
          <div className="logo">verif.</div>
          <div className="header-right">
            <Link to="/admin" className="admin-link">Admin Panel</Link>
            <div className="user-profile">
              <img src="https://ui-avatars.com/api/?name=Burhanul+Islam&background=ea580c&color=fff" alt="Avatar" className="avatar" />
              <div className="user-info">
                <span className="user-name">Burhanul Islam</span>
                <span className="user-id">126464356</span>
              </div>
            </div>
          </div>
        </header>
        
        <main>
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/practice" element={<Practice />} />
            <Route path="/results" element={<Results />} />
            <Route path="/admin/*" element={<AdminDashboard />} />
          </Routes>
        </main>
      </div>
    </Router>
  );
}

export default App;
