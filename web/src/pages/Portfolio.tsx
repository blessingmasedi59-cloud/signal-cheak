"""Portfolio Page"""
import React, { useEffect, useState } from 'react';
import './Portfolio.css';

function Portfolio() {
  const [holdings, setHoldings] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchHoldings = async () => {
      try {
        const response = await fetch('/api/v1/portfolio/holdings', {
          headers: {
            'Authorization': `Bearer ${localStorage.getItem('access_token')}`
          }
        });
        const data = await response.json();
        setHoldings(data);
      } catch (error) {
        console.error('Error fetching holdings:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchHoldings();
  }, []);

  return (
    <div className="portfolio">
      <div className="portfolio-header">
        <h1>My Portfolio</h1>
      </div>

      {loading ? (
        <div className="loading">Loading holdings...</div>
      ) : (
        <div className="holdings-list">
          {holdings.length === 0 ? (
            <div className="empty-state">
              <p>No holdings yet. Start investing or add holdings to track.</p>
            </div>
          ) : (
            <table className="holdings-table">
              <thead>
                <tr>
                  <th>Symbol</th>
                  <th>Name</th>
                  <th>Type</th>
                  <th>Quantity</th>
                  <th>Avg Price</th>
                  <th>Current Price</th>
                  <th>Value</th>
                  <th>Gain/Loss</th>
                  <th>%</th>
                </tr>
              </thead>
              <tbody>
                {holdings.map((holding) => (
                  <tr key={holding.id}>
                    <td className="symbol">{holding.symbol}</td>
                    <td>{holding.name}</td>
                    <td>{holding.asset_type}</td>
                    <td>{holding.quantity.toFixed(2)}</td>
                    <td>${holding.average_price.toFixed(2)}</td>
                    <td>${holding.current_price.toFixed(2)}</td>
                    <td>${holding.current_value.toFixed(2)}</td>
                    <td className={holding.gains >= 0 ? 'positive' : 'negative'}>
                      ${holding.gains.toFixed(2)}
                    </td>
                    <td className={holding.gains_percentage >= 0 ? 'positive' : 'negative'}>
                      {holding.gains_percentage.toFixed(2)}%
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          )}
        </div>
      )}
    </div>
  );
}

export default Portfolio;
