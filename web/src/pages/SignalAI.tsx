"""Signal AI Assistant Page"""
import React, { useState } from 'react';
import './SignalAI.css';

function SignalAI() {
  const [query, setQuery] = useState('');
  const [messages, setMessages] = useState<Array<{role: string, content: string}>>([]);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!query.trim()) return;

    setMessages([...messages, { role: 'user', content: query }]);
    setLoading(true);

    try {
      const response = await fetch('/api/v1/ai/ask', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${localStorage.getItem('access_token')}`
        },
        body: JSON.stringify({ question: query })
      });
      const data = await response.json();
      setMessages(prev => [...prev, { role: 'assistant', content: data.response }]);
    } catch (error) {
      console.error('Error:', error);
      setMessages(prev => [...prev, { role: 'assistant', content: 'Error getting response.' }]);
    } finally {
      setLoading(false);
      setQuery('');
    }
  };

  return (
    <div className="signal-ai">
      <div className="ai-header">
        <h1>Signal AI Assistant</h1>
        <p>Ask me anything about investing, trading, or market analysis</p>
      </div>

      <div className="ai-chat">
        <div className="messages">
          {messages.length === 0 && (
            <div className="welcome-message">
              <h2>Welcome to Signal AI</h2>
              <p>I can help you with:</p>
              <ul>
                <li>Explaining technical indicators</li>
                <li>Analyzing chart patterns</li>
                <li>Discussing investment strategies</li>
                <li>Comparing companies</li>
                <li>Understanding financial concepts</li>
              </ul>
              <p><strong>Disclaimer:</strong> This is educational information only, not financial advice.</p>
            </div>
          )}
          
          {messages.map((msg, idx) => (
            <div key={idx} className={`message ${msg.role}`}>
              <div className="message-content">{msg.content}</div>
            </div>
          ))}
          
          {loading && <div className="message assistant"><div className="typing">Thinking...</div></div>}
        </div>

        <form onSubmit={handleSubmit} className="input-form">
          <textarea
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Ask me anything about investing..."
            rows={3}
          />
          <button type="submit" className="btn btn-primary" disabled={loading}>
            {loading ? 'Thinking...' : 'Send'}
          </button>
        </form>
      </div>
    </div>
  );
}

export default SignalAI;
