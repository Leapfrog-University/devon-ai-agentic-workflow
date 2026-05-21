import { useState } from 'react';
import { BrowserRouter, Routes, Route, Link, useLocation } from 'react-router-dom';
import { Utensils, Users, LayoutDashboard } from 'lucide-react';
import MenuComponent from './components/MenuComponent';
import UserComponent from './components/UserComponent';
import Dashboard from './components/Dashboard';

function Sidebar() {
  const location = useLocation();
  const path = location.pathname;

  return (
    <div className="glass sidebar">
      <div className="logo">
        <Utensils color="var(--primary)" /> Smart Menu
      </div>
      
      <Link to="/" className={`nav-item ${path === '/' ? 'active' : ''}`}>
        <LayoutDashboard size={18} /> Dashboard
      </Link>
      <Link to="/menus" className={`nav-item ${path === '/menus' ? 'active' : ''}`}>
        <Utensils size={18} /> Menu Items
      </Link>
      <Link to="/users" className={`nav-item ${path === '/users' ? 'active' : ''}`}>
        <Users size={18} /> User Profiles
      </Link>

      <div style={{ marginTop: 'auto', fontSize: '0.75rem', color: 'var(--border)', textAlign: 'center' }}>
         AI-Powered Recommender System
      </div>
    </div>
  );
}


function App() {
  return (
    <BrowserRouter>
      <div className="layout">
        <Sidebar />
        <main className="main-content">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/menus" element={<MenuComponent />} />
            <Route path="/users" element={<UserComponent />} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  );
}

export default App;
