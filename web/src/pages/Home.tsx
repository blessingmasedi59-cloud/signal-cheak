"""Home/Landing Page"""
import React from 'react';
import { Link } from 'react-router-dom';
import './Home.css';

function Home() {
  return (
    <div className="home">
      <header className="hero">
        <div className="hero-content">
          <h1>Trade Smarter. Invest Better.</h1>
          <p className="tagline">
            AI-powered platform for market analysis, portfolio tracking, and informed investing
          </p>
          <div className="hero-buttons">
            <Link to="/register" className="btn btn-primary btn-large">
              Get Started Free
            </Link>
            <Link to="/login" className="btn btn-secondary btn-large">
              Sign In
            </Link>
          </div>
        </div>
      </header>

      <section className="features">
        <h2>Powerful Features</h2>
        <div className="features-grid">
          <div className="feature-card">
            <div className="feature-icon">📊</div>
            <h3>Real-time Market Data</h3>
            <p>Access live prices for stocks, crypto, forex, commodities, and ETFs</p>
          </div>
          
          <div className="feature-card">
            <div className="feature-icon">🤖</div>
            <h3>Signal AI Assistant</h3>
            <p>Get AI-powered insights and educational explanations for trading concepts</p>
          </div>
          
          <div className="feature-card">
            <div className="feature-icon">📈</div>
            <h3>Technical Analysis</h3>
            <p>14+ professional indicators with automated pattern recognition</p>
          </div>
          
          <div className="feature-card">
            <div className="feature-icon">💼</div>
            <h3>Portfolio Tracking</h3>
            <p>Real-time portfolio monitoring with performance analytics</p>
          </div>
          
          <div className="feature-card">
            <div className="feature-icon">🎮</div>
            <h3>Paper Trading</h3>
            <p>Practice trading with virtual cash without real money risk</p>
          </div>
          
          <div className="feature-card">
            <div className="feature-icon">🔔</div>
            <h3>Smart Alerts</h3>
            <p>Set up price alerts, earnings notifications, and economic calendar events</p>
          </div>
        </div>
      </section>

      <section className="pricing">
        <h2>Choose Your Plan</h2>
        <div className="pricing-grid">
          <div className="pricing-card">
            <h3>Free</h3>
            <p className="price">$0/month</p>
            <ul>
              <li>Real-time market data</li>
              <li>5 watchlists</li>
              <li>Basic alerts</li>
              <li>Limited AI features</li>
            </ul>
            <button className="btn btn-secondary">Get Started</button>
          </div>
          
          <div className="pricing-card featured">
            <h3>Pro</h3>
            <p className="price">$9.99/month</p>
            <ul>
              <li>Everything in Free</li>
              <li>Unlimited watchlists</li>
              <li>Advanced indicators</li>
              <li>Full AI features</li>
              <li>Paper trading</li>
              <li>Priority support</li>
            </ul>
            <button className="btn btn-primary">Start Free Trial</button>
          </div>
          
          <div className="pricing-card">
            <h3>Enterprise</h3>
            <p className="price">Custom</p>
            <ul>
              <li>Everything in Pro</li>
              <li>API access</li>
              <li>Custom integrations</li>
              <li>Dedicated support</li>
              <li>White-label options</li>
            </ul>
            <button className="btn btn-secondary">Contact Sales</button>
          </div>
        </div>
      </section>

      <footer className="footer">
        <p>&copy; 2024 Signal Cheak. All rights reserved.</p>
        <p>Disclaimer: Signal Cheak provides educational information only. Always do your own research before investing.</p>
      </footer>
    </div>
  );
}

export default Home;
