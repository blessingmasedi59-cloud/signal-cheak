# Signal Cheak 📈

**Trade Smarter. Invest Better.**

Signal Cheak is a production-ready AI-powered investing and trading platform that helps investors and traders analyze financial markets, understand market signals, track portfolios, learn investing, and make informed decisions.

## 🌟 Features

### Core Features
- **AI Market Intelligence** - Signal AI assistant for comprehensive market analysis
- **Real-time Market Data** - Stocks, Crypto, Forex, Commodities, ETFs
- **Technical Analysis** - 14+ professional indicators with AI interpretation
- **Chart Patterns** - Automatic pattern detection and analysis
- **Candlestick Recognition** - 10+ candlestick pattern identification
- **Portfolio Tracking** - Real-time performance monitoring
- **Paper Trading** - Risk-free practice trading simulator
- **Watchlists & Alerts** - Custom alerts with push notifications
- **Financial News** - AI-summarized market news
- **Economic Calendar** - Key financial events and schedules

### Authentication & Security
- Email, Google, Apple login
- Two-Factor Authentication (2FA)
- Biometric login support
- Secure password hashing (bcrypt)
- JWT token-based authentication
- Session management

### Subscription System
- Monthly, Quarterly, Annual plans
- Multiple payment providers
- License key validation
- Device limits per subscription
- Automatic renewal
- Invoice generation
- Coupon/Discount system

## 🏗️ Architecture

```
signal-cheak/
├── backend/                 # FastAPI Python backend
│   ├── app/                 # Main application code
│   ├── migrations/          # Database migrations
│   ├── tests/               # Unit and integration tests
│   └── requirements.txt     # Python dependencies
├── web/                     # React web application
│   ├── src/                 # React components and pages
│   ├── public/              # Static assets
│   └── package.json         # Node dependencies
├── mobile/                  # React Native mobile apps
│   ├── android/             # Android-specific code
│   ├── ios/                 # iOS-specific code
│   └── src/                 # Shared mobile code
├── docker/                  # Docker configurations
├── docs/                    # Documentation
└── scripts/                 # Utility scripts
```

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- Node.js 18+
- PostgreSQL 14+
- Docker & Docker Compose

### Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
alembic upgrade head
uvicorn main:app --reload
```

The backend will be available at `http://localhost:8000`
API docs: `http://localhost:8000/docs`

### Web Setup
```bash
cd web
npm install
cp .env.example .env.local
npm run dev
```

The web app will be available at `http://localhost:3000`

### Mobile Setup
```bash
cd mobile
npm install
npm run android  # or npm run ios
```

### Docker Setup (Recommended for Production)
```bash
docker-compose up -d
```

## 📚 Documentation

See `/docs` directory for:
- API Documentation
- Database Schema
- Architecture Guide
- Development Guide
- Deployment Guide
- Integration Guides

## 🔐 Security

- JWT authentication with refresh tokens
- Secure password hashing (bcrypt)
- Rate limiting on API endpoints
- CORS protection
- SQL injection prevention
- XSS protection
- CSRF protection
- 2FA/MFA protection
- License key validation
- Device tracking and limits

## 💳 Subscription & Licensing

### Plans
- **Free** - Basic market data, limited features
- **Pro** - Monthly - Full access to all features
- **Pro** - Quarterly - Discounted 3-month plan
- **Pro** - Annual - Best value yearly plan
- **Enterprise** - Custom pricing and support

### Payment Integration
- Stripe integration
- PayPal integration
- Support for multiple currencies
- Automatic invoice generation
- Payment history tracking

## 🧪 Testing

```bash
# Backend tests
cd backend
pytest tests/ --cov=app

# Web tests
cd web
npm run test -- --coverage
```

## 📦 Deployment

### Production Deployment
```bash
docker-compose -f docker-compose.prod.yml up -d
```

### Environment Variables
Copy `.env.example` to `.env` and configure:
```
DATABASE_URL=postgresql://user:password@host/dbname
JWT_SECRET_KEY=your-secret-key
STRIPE_API_KEY=your-stripe-key
OPENAI_API_KEY=your-openai-key
# See .env.example for all variables
```

## 🤝 Contributing

1. Create a feature branch (`git checkout -b feature/amazing-feature`)
2. Commit changes (`git commit -m 'Add amazing feature'`)
3. Push to branch (`git push origin feature/amazing-feature`)
4. Open a Pull Request

## 📖 API Documentation

API endpoints are documented in `/docs/API.md` and available via Swagger UI at `/docs`

Key endpoints:
- `POST /api/auth/register` - User registration
- `POST /api/auth/login` - User login
- `GET /api/market/stocks/{symbol}` - Stock data
- `GET /api/market/crypto/{symbol}` - Cryptocurrency data
- `GET /api/portfolio` - Portfolio information
- `POST /api/trades` - Create trade (paper trading)
- `GET /api/watchlist` - Get watchlist

## 🐛 Support & Issues

For issues and questions, please:
1. Check existing issues
2. Create a new issue with detailed information
3. Include error messages and logs
4. Specify your environment (OS, Python version, etc.)

## 📄 License

MIT License - See LICENSE file

## 👨‍💻 Author

Blessingmasedi59-cloud

## 🙏 Acknowledgments

- Built with FastAPI, React, React Native
- Market data from multiple financial APIs
- AI-powered by OpenAI GPT
- Design inspired by TradingView, Bloomberg, Robinhood

---

**Last Updated**: 2024
**Version**: 1.0.0
**Status**: In Development
