"""Sidebar Navigation Component"""
import React from 'react';
import { Link } from 'react-router-dom';
import './Sidebar.css';

function Sidebar() {
  return (
    <aside className="sidebar">
      <nav className="sidebar-menu">
        <div className="menu-section">
          <h3>Portfolio</h3>
          <Link to="/portfolio">Overview</Link>
          <Link to="/portfolio/holdings">Holdings</Link>
          <Link to="/portfolio/performance">Performance</Link>
          <Link to="/portfolio/allocation">Asset Allocation</Link>
        </div>
        
        <div className="menu-section">
          <h3>Trading</h3>
          <Link to="/trades">Paper Trading</Link>
          <Link to="/trades/history">Trade History</Link>
          <Link to="/journal">Trading Journal</Link>
        </div>
        
        <div className="menu-section">
          <h3>Tools</h3>
          <Link to="/watchlist">Watchlists</Link>
          <Link to="/alerts">Price Alerts</Link>
          <Link to="/ai">Signal AI</Link>
          <Link to="/news">Financial News</Link>
        </div>
        
        <div className="menu-section">
          <h3>Account</h3>
          <Link to="/subscription">Subscription</Link>
          <Link to="/settings">Settings</Link>
          <Link to="/support">Support</Link>
        </div>
      </nav>
    </aside>
  );
}

export default Sidebar;
