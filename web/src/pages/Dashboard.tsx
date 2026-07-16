"""Dashboard Page"""
import React, { useEffect, useState } from 'react';
import { useAppSelector } from '../hooks';
import './Dashboard.css';

function Dashboard() {
  const { user } = useAppSelector(state => state.auth);
  const [portfolio, setPortfolio] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Fetch portfolio data
    const fetchPortfolio = async () => {
      try {
        const response = await fetch('/api/v1/portfolio/', {
          headers: {
            'Authorization': `Bearer ${localStorage.getItem('access_token')}`
          }
        });
        const data = await response.json();
        setPortfolio(data);
      } catch (error) {
        console.error('Error fetching portfolio:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchPortfolio();
  }, []);

  return (
    <div className="dashboard">
      <div className="dashboard-header">
        <h1>Welcome back, {user?.full_name}!</h1>
        <p>Here's your investment overview</p>
      </div>

      {loading ? (
        <div className="loading">Loading portfolio data...</div>
      ) : (
        <div className="dashboard-grid">
          <div className="card portfolio-summary">
            <h2>Portfolio Summary</h2>
            <div className="summary-item">
              <span>Total Value</span>
              <span className="amount">${portfolio?.total_value?.toFixed(2) || '0.00'}</span>
            </div>
            <div className="summary-item">
              <span>Total Invested</span>
              <span className="amount">${portfolio?.total_invested?.toFixed(2) || '0.00'}</span>
            </div>
            <div className="summary-item">
              <span>Total Gains/Losses</span>
              <span className={`amount ${portfolio?.total_gains >= 0 ? 'positive' : 'negative'}`}>
                ${portfolio?.total_gains?.toFixed(2) || '0.00'}
                ({portfolio?.total_gains_percentage?.toFixed(2) || '0.00'}%)
              </span>
            </div>
          </div>

          <div className="card market-stats">
            <h2>Market Overview</h2>
            <div className="stat-row">
              <span>Top Gainer</span>
              <span className="positive">+5.32%</span>
            </div>
            <div className="stat-row">
              <span>Top Loser</span>
              <span className="negative">-2.15%</span>
            </div>
            <div className="stat-row">
              <span>Market Sentiment</span>
              <span>Bullish</span>
            </div>
          </div>

          <div className="card quick-actions">
            <h2>Quick Actions</h2>
            <button className="btn btn-secondary">Add Holding</button>
            <button className="btn btn-secondary">Create Watchlist</button>
            <button className="btn btn-secondary">Set Price Alert</button>
            <button className="btn btn-secondary">Start Paper Trade</button>
          </div>
        </div>
      )}
    </div>
  );
}

export default Dashboard;
