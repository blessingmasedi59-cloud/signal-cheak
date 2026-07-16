"""README for Backend API"""

# Signal Check Backend API

A FastAPI-based backend for real-time financial signal analysis and portfolio management.

## Features

- User authentication with JWT tokens
- Real-time trading signal generation
- Portfolio and position tracking
- Price and trend alerts
- Technical analysis integration
- PostgreSQL database
- Redis caching
- Docker containerization

## Prerequisites

- Python 3.11+
- PostgreSQL 15+
- Redis 7+
- Docker & Docker Compose (optional)

## Installation

### Local Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\\Scripts\\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Update .env with your configuration
```

### Docker Setup

```bash
# Build and start containers
docker-compose up -d

# View logs
docker-compose logs -f backend
```

## Running the Application

### Local Development

```bash
# Start PostgreSQL and Redis
# (ensure they are running)

# Run the application
uvicorn app.main:app --reload

# API will be available at http://localhost:8000
# API docs at http://localhost:8000/api/docs
```

### Docker

```bash
docker-compose up
```

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - User login
- `POST /api/v1/auth/refresh` - Refresh access token

### Users
- `GET /api/v1/users/me` - Get current user profile
- `GET /api/v1/users/{user_id}` - Get user by ID
- `PUT /api/v1/users/me` - Update user profile

### Signals
- `GET /api/v1/signals` - Get user's signals
- `POST /api/v1/signals` - Create new signal
- `GET /api/v1/signals/{signal_id}` - Get signal details
- `PUT /api/v1/signals/{signal_id}` - Update signal
- `DELETE /api/v1/signals/{signal_id}` - Delete signal

### Analysis
- `POST /api/v1/analysis/analyze` - Analyze symbol
- `GET /api/v1/analysis/technical/{symbol}` - Get technical indicators

## Database Models

- **User** - User accounts and profiles
- **Signal** - Trading signals
- **Portfolio** - User portfolios
- **Position** - Individual positions in portfolios
- **Alert** - Price and trend alerts
- **Notification** - User notifications

## Configuration

All configuration is managed via environment variables in `.env` file:

```env
DATABASE_URL=postgresql://user:password@localhost:5432/signal_cheak
SECRET_KEY=your-super-secret-key
SIGNAL_AI_API_KEY=your-api-key
CORS_ORIGINS=["http://localhost:3000"]
```

## Testing

```bash
pytest
```

## Development

The backend follows clean architecture principles:

```
app/
├── core/           # Configuration, database, security
├── models/         # SQLAlchemy models
├── schemas/        # Pydantic schemas
├── api/            # API routes and endpoints
├── services/       # Business logic
└── main.py         # Application entry point
```

## License

MIT License
