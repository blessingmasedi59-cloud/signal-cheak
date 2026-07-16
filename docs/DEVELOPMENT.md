# Development Guide

## Getting Started

### Prerequisites
- Python 3.10+
- Node.js 18+
- PostgreSQL 14+
- Redis 7+
- Docker & Docker Compose (recommended)

### Installation

#### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your configuration
alembic upgrade head
uvicorn main:app --reload
```

#### Web Frontend
```bash
cd web
npm install
cp .env.example .env.local
# Edit .env.local with your configuration
npm start
```

#### Mobile Apps
```bash
cd mobile
npm install
npm run android  # or npm run ios
```

#### Docker (Recommended)
```bash
docker-compose up -d
```

This starts:
- PostgreSQL on port 5432
- Redis on port 6379
- Backend on port 8000
- Web frontend on port 3000

## Project Structure

```
signal-cheak/
├── backend/                    # FastAPI backend
│   ├── app/
│   │   ├── api/               # API endpoints
│   │   │   └── v1/
│   │   │       └── endpoints/ # Route handlers
│   │   ├── core/              # Core utilities
│   │   │   ├── config.py      # Configuration
│   │   │   ├── database.py    # Database setup
│   │   │   ├── security.py    # Auth & security
│   │   │   └── exceptions.py  # Error handling
│   │   ├── models/            # Database models
│   │   ├── services/          # Business logic
│   │   └── schemas/           # Pydantic schemas
│   ├── main.py                # App entry point
│   ├── requirements.txt        # Python dependencies
│   └── Dockerfile             # Docker configuration
├── web/                        # React web app
│   ├── src/
│   │   ├── pages/             # Page components
│   │   ├── components/        # Reusable components
│   │   ├── store/             # Redux store
│   │   │   └── slices/        # Redux slices
│   │   ├── hooks/             # Custom hooks
│   │   ├── services/          # API services
│   │   └── styles/            # CSS files
│   ├── package.json           # NPM dependencies
│   ├── Dockerfile             # Docker configuration
│   └── nginx.conf             # Nginx config
├── mobile/                     # React Native apps
│   ├── src/
│   │   ├── screens/           # Screen components
│   │   ├── components/        # Reusable components
│   │   ├── store/             # Redux store
│   │   ├── services/          # API services
│   │   └── hooks/             # Custom hooks
│   └── package.json           # NPM dependencies
├── docker-compose.yml         # Docker compose config
└── docs/                       # Documentation
```

## Environment Variables

See `.env.example` files in backend and web directories.

Key variables:
- `DATABASE_URL`: PostgreSQL connection string
- `JWT_SECRET_KEY`: Secret for JWT tokens
- `OPENAI_API_KEY`: OpenAI API key for AI features
- `STRIPE_API_KEY`: Stripe API key for payments
- `REACT_APP_API_URL`: API base URL for frontend

## Testing

### Backend Tests
```bash
cd backend
pytest tests/ --cov=app
```

### Web Tests
```bash
cd web
npm test
```

## Code Style

### Backend
- Follow PEP 8
- Use type hints
- Run `black` for formatting: `black app/`
- Run `flake8` for linting: `flake8 app/`

### Frontend
- Use TypeScript
- Follow ESLint rules
- Use Prettier for formatting: `prettier --write src/`

## Database Migrations

Using Alembic:
```bash
# Create migration
alembic revision --autogenerate -m "Description"

# Apply migrations
alembic upgrade head

# Rollback
alembic downgrade -1
```

## API Development

1. Define Pydantic schema in `app/schemas/`
2. Define database model in `app/models/`
3. Create service layer in `app/services/`
4. Add endpoint in `app/api/v1/endpoints/`
5. Include router in `app/api/v1/router.py`
6. Document in API docs

## Deployment

### Production Checklist
- [ ] Set `DEBUG=False`
- [ ] Set strong `JWT_SECRET_KEY`
- [ ] Configure CORS origins
- [ ] Set up SSL/TLS
- [ ] Configure database backups
- [ ] Set up monitoring & logging
- [ ] Configure CI/CD pipeline
- [ ] Set up automated tests
- [ ] Review security settings
- [ ] Configure rate limiting

### Deployment Options
- Docker to Heroku, Railway, Render
- Kubernetes deployment
- AWS, Google Cloud, Azure
- DigitalOcean
