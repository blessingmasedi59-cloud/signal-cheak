# Deployment Guide

## Production Deployment

### Prerequisites
- Docker installed
- PostgreSQL database
- Redis instance
- Payment provider accounts (Stripe/PayPal)
- Email service (SendGrid, AWS SES, etc.)
- AI service keys (OpenAI)
- Market data API keys

### Environment Setup

1. Create production `.env` file:
```bash
cp backend/.env.example backend/.env.production
```

2. Configure all required variables:
```env
ENVIRONMENT=production
DEBUG=False
DATABASE_URL=postgresql://user:password@db.example.com/signal_cheak
REDIS_URL=redis://redis.example.com:6379/0
JWT_SECRET_KEY=<strong-random-key>
STRIPE_API_KEY=<your-stripe-key>
# ... other keys
```

### Docker Deployment

#### Using Docker Compose
```bash
docker-compose -f docker-compose.prod.yml up -d
```

#### Manual Docker Build
```bash
# Build images
docker build -t signal-cheak-backend:latest ./backend
docker build -t signal-cheak-web:latest ./web

# Push to registry
docker push your-registry/signal-cheak-backend:latest
docker push your-registry/signal-cheak-web:latest
```

### Kubernetes Deployment

1. Create namespaces:
```bash
kubectl create namespace signal-cheak
```

2. Create secrets:
```bash
kubectl create secret generic signal-cheak-secrets \
  --from-file=.env.production \
  -n signal-cheak
```

3. Deploy:
```bash
kubectl apply -f k8s/ -n signal-cheak
```

### Cloud Platforms

#### Heroku
```bash
heroku login
heroku create signal-cheak
git push heroku main
heroku config:set ENVIRONMENT=production
heroku addons:create heroku-postgresql:standard-0
heroku addons:create heroku-redis:premium-0
```

#### AWS EC2
1. Launch EC2 instance (Ubuntu 22.04)
2. Install Docker and Docker Compose
3. Clone repository
4. Configure environment variables
5. Run `docker-compose -f docker-compose.prod.yml up -d`

#### Google Cloud Run
```bash
gcloud run deploy signal-cheak-backend \
  --source . \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

### Database Setup

1. Create database:
```sql
CREATE DATABASE signal_cheak OWNER signal_cheak_user;
```

2. Run migrations:
```bash
alembic upgrade head
```

3. Seed data (optional):
```bash
python scripts/seed_data.py
```

### SSL/TLS Configuration

Using Let's Encrypt with Nginx:
```bash
swap certbot \
  --nginx \
  -d signalcheak.com \
  -d www.signalcheak.com
```

### Monitoring & Logging

#### Application Monitoring
- Sentry: Crash reporting
- New Relic: Performance monitoring
- DataDog: Infrastructure monitoring

#### Logging
```python
# Use centralized logging
import logging
import sentry_sdk

sentry_sdk.init(
    dsn="your-sentry-dsn",
    environment="production",
    traces_sample_rate=0.1
)
```

### Backup & Recovery

#### Database Backups
```bash
# Daily backup
wget "https://example.com/backup.sh" -O - | bash
```

#### Automated Backups (AWS RDS)
- Enable automatic backups
- Set retention to 30 days
- Enable Multi-AZ for high availability

### Security

1. Enable firewall rules
2. Use VPN for database access
3. Enable API rate limiting
4. Configure CORS properly
5. Use environment-specific secrets
6. Enable HTTPS everywhere
7. Regular security updates
8. SQL injection prevention (SQLAlchemy ORM)
9. XSS protection (React escaping)
10. CSRF tokens for forms

### Performance Optimization

1. Enable caching (Redis)
2. Database query optimization
3. CDN for static assets (CloudFront, Cloudflare)
4. Image optimization
5. Compression (gzip)
6. Load balancing (Nginx, HAProxy)
7. Database indexing
8. Query pagination

### Maintenance

#### Health Checks
```bash
curl https://signalcheak.com/health
```

#### Log Monitoring
```bash
tail -f logs/signal_cheak.log
```

#### Database Maintenance
```sql
-- Vacuum database
VACUUM ANALYZE;

-- Check index usage
SELECT * FROM pg_stat_user_indexes;
```

### Rollback Procedure

1. Keep previous Docker images
2. Maintain database backup
3. Test rollback process
4. Document rollback steps
5. Practice disaster recovery
