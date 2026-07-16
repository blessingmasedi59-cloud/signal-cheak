# Database Schema

## Overview

Signal Cheak uses PostgreSQL for data persistence. Below is the complete database schema.

## Tables

### users
Stores user account information.

```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    username VARCHAR(100) UNIQUE NOT NULL,
    full_name VARCHAR(255) NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    profile_picture VARCHAR(500),
    country VARCHAR(100),
    preferred_currency VARCHAR(3) DEFAULT 'USD',
    investment_experience VARCHAR(50),
    is_active BOOLEAN DEFAULT FALSE,
    is_verified BOOLEAN DEFAULT FALSE,
    is_2fa_enabled BOOLEAN DEFAULT FALSE,
    two_fa_secret VARCHAR(255),
    google_id VARCHAR(255) UNIQUE,
    apple_id VARCHAR(255) UNIQUE,
    email_verified_at DATETIME,
    verification_code VARCHAR(6),
    verification_code_expires_at DATETIME,
    password_reset_token VARCHAR(255),
    password_reset_expires_at DATETIME,
    notifications_enabled BOOLEAN DEFAULT TRUE,
    email_alerts BOOLEAN DEFAULT TRUE,
    push_alerts BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT NOW(),
    updated_at DATETIME DEFAULT NOW(),
    last_login DATETIME,
    last_login_ip VARCHAR(45)
);
```

### subscription_plans
Defines available subscription tiers.

```sql
CREATE TABLE subscription_plans (
    id INTEGER PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    plan_type VARCHAR(50) NOT NULL UNIQUE,
    price FLOAT NOT NULL,
    currency VARCHAR(3) DEFAULT 'USD',
    billing_period_days INTEGER NOT NULL,
    max_watchlists INTEGER DEFAULT 5,
    max_alerts INTEGER DEFAULT 10,
    max_devices INTEGER DEFAULT 1,
    ai_analysis_requests INTEGER DEFAULT 50,
    advanced_indicators BOOLEAN DEFAULT FALSE,
    paper_trading BOOLEAN DEFAULT FALSE,
    priority_support BOOLEAN DEFAULT FALSE,
    is_active BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT NOW(),
    updated_at DATETIME DEFAULT NOW()
);
```

### subscriptions
User subscription records.

```sql
CREATE TABLE subscriptions (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL FOREIGN KEY,
    plan_id INTEGER NOT NULL FOREIGN KEY,
    license_key VARCHAR(50) UNIQUE NOT NULL,
    license_key_activated BOOLEAN DEFAULT FALSE,
    started_at DATETIME DEFAULT NOW(),
    expires_at DATETIME NOT NULL,
    renew_at DATETIME,
    cancelled_at DATETIME,
    is_active BOOLEAN DEFAULT TRUE,
    auto_renew BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT NOW(),
    updated_at DATETIME DEFAULT NOW()
);
```

### portfolios
User portfolio records.

```sql
CREATE TABLE portfolios (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL UNIQUE FOREIGN KEY,
    total_value FLOAT DEFAULT 0.0,
    total_invested FLOAT DEFAULT 0.0,
    total_gains FLOAT DEFAULT 0.0,
    total_gains_percentage FLOAT DEFAULT 0.0,
    created_at DATETIME DEFAULT NOW(),
    updated_at DATETIME DEFAULT NOW()
);
```

### holdings
Portfolio holdings.

```sql
CREATE TABLE holdings (
    id INTEGER PRIMARY KEY,
    portfolio_id INTEGER NOT NULL FOREIGN KEY,
    symbol VARCHAR(20) NOT NULL,
    asset_type VARCHAR(20) NOT NULL,
    name VARCHAR(255) NOT NULL,
    quantity FLOAT NOT NULL,
    average_price FLOAT NOT NULL,
    current_price FLOAT NOT NULL,
    total_invested FLOAT NOT NULL,
    current_value FLOAT NOT NULL,
    gains FLOAT NOT NULL,
    gains_percentage FLOAT NOT NULL,
    purchased_at DATETIME NOT NULL,
    created_at DATETIME DEFAULT NOW(),
    updated_at DATETIME DEFAULT NOW()
);
```

### watchlists
User watchlists.

```sql
CREATE TABLE watchlists (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL FOREIGN KEY,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    is_default INTEGER DEFAULT 0,
    created_at DATETIME DEFAULT NOW(),
    updated_at DATETIME DEFAULT NOW()
);
```

### watchlist_items
Items in watchlists.

```sql
CREATE TABLE watchlist_items (
    id INTEGER PRIMARY KEY,
    watchlist_id INTEGER NOT NULL FOREIGN KEY,
    symbol VARCHAR(20) NOT NULL,
    asset_type VARCHAR(20) NOT NULL,
    name VARCHAR(255) NOT NULL,
    notes TEXT,
    added_at DATETIME DEFAULT NOW()
);
```

### trades
Paper trading records.

```sql
CREATE TABLE trades (
    id INTEGER PRIMARY KEY,
    portfolio_id INTEGER NOT NULL FOREIGN KEY,
    symbol VARCHAR(20) NOT NULL,
    asset_type VARCHAR(20) NOT NULL,
    trade_type VARCHAR(10) NOT NULL,
    quantity FLOAT NOT NULL,
    price FLOAT NOT NULL,
    commission FLOAT DEFAULT 0.0,
    total_value FLOAT NOT NULL,
    stop_loss FLOAT,
    take_profit FLOAT,
    status VARCHAR(20) DEFAULT 'PENDING',
    executed_at DATETIME,
    created_at DATETIME DEFAULT NOW(),
    updated_at DATETIME DEFAULT NOW()
);
```

### price_alerts
Price alerts for assets.

```sql
CREATE TABLE price_alerts (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL FOREIGN KEY,
    symbol VARCHAR(20) NOT NULL,
    asset_type VARCHAR(20) NOT NULL,
    alert_type VARCHAR(30) NOT NULL,
    trigger_value FLOAT NOT NULL,
    current_value FLOAT NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    triggered BOOLEAN DEFAULT FALSE,
    triggered_at DATETIME,
    notify_email BOOLEAN DEFAULT TRUE,
    notify_push BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT NOW(),
    updated_at DATETIME DEFAULT NOW(),
    expires_at DATETIME
);
```

### payments
Payment records.

```sql
CREATE TABLE payments (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL FOREIGN KEY,
    subscription_id INTEGER NOT NULL FOREIGN KEY,
    provider VARCHAR(50) NOT NULL,
    provider_transaction_id VARCHAR(255) UNIQUE NOT NULL,
    amount FLOAT NOT NULL,
    currency VARCHAR(3) DEFAULT 'USD',
    discount_amount FLOAT DEFAULT 0.0,
    total_amount FLOAT NOT NULL,
    status VARCHAR(20) DEFAULT 'PENDING',
    created_at DATETIME DEFAULT NOW(),
    completed_at DATETIME
);
```

### invoices
Invoice records.

```sql
CREATE TABLE invoices (
    id INTEGER PRIMARY KEY,
    payment_id INTEGER NOT NULL FOREIGN KEY,
    user_id INTEGER NOT NULL FOREIGN KEY,
    invoice_number VARCHAR(50) UNIQUE NOT NULL,
    description TEXT NOT NULL,
    subtotal FLOAT NOT NULL,
    tax FLOAT DEFAULT 0.0,
    discount FLOAT DEFAULT 0.0,
    total FLOAT NOT NULL,
    issued_at DATETIME DEFAULT NOW(),
    due_at DATETIME NOT NULL,
    paid_at DATETIME
);
```

### coupons
Discount coupons.

```sql
CREATE TABLE coupons (
    id INTEGER PRIMARY KEY,
    code VARCHAR(50) UNIQUE NOT NULL,
    description VARCHAR(255),
    discount_type VARCHAR(20) NOT NULL,
    discount_value FLOAT NOT NULL,
    max_discount FLOAT,
    usage_limit INTEGER,
    usage_count INTEGER DEFAULT 0,
    per_user_limit INTEGER DEFAULT 1,
    valid_from DATETIME NOT NULL,
    valid_until DATETIME NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT NOW(),
    updated_at DATETIME DEFAULT NOW()
);
```

### device_sessions
Device tracking for subscription limits.

```sql
CREATE TABLE device_sessions (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL FOREIGN KEY,
    subscription_id INTEGER NOT NULL FOREIGN KEY,
    device_id VARCHAR(255) UNIQUE NOT NULL,
    device_name VARCHAR(255) NOT NULL,
    device_type VARCHAR(50) NOT NULL,
    os VARCHAR(50) NOT NULL,
    app_version VARCHAR(20) NOT NULL,
    ip_address VARCHAR(45) NOT NULL,
    user_agent VARCHAR(500),
    is_active BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT NOW(),
    last_active_at DATETIME DEFAULT NOW()
);
```

## Indexes

Key indexes for performance:

```sql
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_username ON users(username);
CREATE INDEX idx_subscriptions_user_id ON subscriptions(user_id);
CREATE INDEX idx_portfolios_user_id ON portfolios(user_id);
CREATE INDEX idx_holdings_portfolio_id ON holdings(portfolio_id);
CREATE INDEX idx_watchlists_user_id ON watchlists(user_id);
CREATE INDEX idx_trades_portfolio_id ON trades(portfolio_id);
CREATE INDEX idx_alerts_user_id ON price_alerts(user_id);
CREATE INDEX idx_payments_user_id ON payments(user_id);
CREATE INDEX idx_device_sessions_user_id ON device_sessions(user_id);
```
