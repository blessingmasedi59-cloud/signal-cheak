"""Market/Stocks Page"""
import React, { useState } from 'react';
import './Market.css';

function Market() {
  const [searchSymbol, setSearchSymbol] = useState('');
  const [searchResults, setSearchResults] = useState<any[]>([]);
  const [selectedStock, setSelectedStock] = useState<any>(null);

  const handleSearch = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!searchSymbol) return;

    try {
      const response = await fetch(`/api/v1/market/stocks/${searchSymbol}`, {
        headers: {
          'Authorization': `Bearer ${localStorage.getItem('access_token')}`
        }
      });
      const data = await response.json();
      setSelectedStock(data);
    } catch (error) {
      console.error('Error fetching stock data:', error);
    }
  };

  return (
    <div className="market">
      <div className="market-header">
        <h1>Market Data & Analysis</h1>
        
        <form onSubmit={handleSearch} className="search-form">
          <input
            type="text"
            value={searchSymbol}
            onChange={(e) => setSearchSymbol(e.target.value.toUpperCase())}
            placeholder="Enter stock symbol (e.g., AAPL)"
          />
          <button type="submit" className="btn btn-primary">Search</button>
        </form>
      </div>

      {selectedStock && (
        <div className="stock-details">
          <div className="card">
            <h2>{selectedStock.symbol}</h2>
            <div className="price-info">
              <div className="price">${selectedStock.price?.toFixed(2) || 'N/A'}</div>
              <div className={`change ${selectedStock.change >= 0 ? 'positive' : 'negative'}`}>
                {selectedStock.change >= 0 ? '+' : ''}{selectedStock.change?.toFixed(2) || '0.00'}
                ({selectedStock.changePercent?.toFixed(2) || '0.00'}%)
              </div>
            </div>
            
            <div className="metrics">
              <div className="metric">
                <span>Market Cap</span>
                <span>${(selectedStock.marketCap / 1e9).toFixed(2)}B</span>
              </div>
              <div className="metric">
                <span>P/E Ratio</span>
                <span>{selectedStock.pe?.toFixed(2) || 'N/A'}</span>
              </div>
              <div className="metric">
                <span>EPS</span>
                <span>${selectedStock.eps?.toFixed(2) || 'N/A'}</span>
              </div>
              <div className="metric">
                <span>Volume</span>
                <span>{(selectedStock.volume / 1e6).toFixed(2)}M</span>
              </div>
            </div>
            
            <button className="btn btn-secondary">Add to Watchlist</button>
          </div>
        </div>
      )}
    </div>
  );
}

export default Market;
