# API Documentation

## Signal Cheak REST API

Base URL: `http://localhost:8000/api/v1`

### Authentication

All authenticated endpoints require a Bearer token in the Authorization header:
```
Authorization: Bearer <access_token>
```

### Response Format

All responses are in JSON format. Successful responses include data, error responses include error details.

## Endpoints

### Authentication

#### Register
- **POST** `/auth/register`
- **Body**: `{email, username, full_name, password, country?, investment_experience?}`
- **Returns**: User ID and confirmation message

#### Login
- **POST** `/auth/login`
- **Body**: `{email, password, device_id?}`
- **Returns**: `{access_token, refresh_token, token_type, expires_in}`

#### Refresh Token
- **POST** `/auth/refresh-token`
- **Body**: `{refresh_token}`
- **Returns**: New access token

#### Verify Email
- **POST** `/auth/verify-email`
- **Body**: `{email, verification_code}`
- **Returns**: Confirmation message

#### Forgot Password
- **POST** `/auth/forgot-password`
- **Body**: `{email}`
- **Returns**: Confirmation message

#### Reset Password
- **POST** `/auth/reset-password`
- **Body**: `{reset_token, new_password}`
- **Returns**: Confirmation message

### Users

#### Get Current User
- **GET** `/users/me` (authenticated)
- **Returns**: User profile information

#### Update User
- **PUT** `/users/me` (authenticated)
- **Body**: `{full_name?, country?, preferred_currency?, investment_experience?, email_alerts?, push_alerts?}`
- **Returns**: Updated user profile

#### Get User Profile
- **GET** `/users/profile/{user_id}`
- **Returns**: Public user profile

### Market Data

#### Get Stock Data
- **GET** `/market/stocks/{symbol}` (authenticated)
- **Returns**: Real-time stock data including price, market cap, P/E ratio, etc.

#### Get Cryptocurrency Data
- **GET** `/market/crypto/{symbol}` (authenticated)
- **Returns**: Real-time crypto data

#### Get Forex Data
- **GET** `/market/forex/{pair}` (authenticated)
- **Returns**: Forex pair data

#### Get Commodity Data
- **GET** `/market/commodities/{symbol}` (authenticated)
- **Returns**: Commodity prices and data

#### Get ETF Data
- **GET** `/market/etf/{symbol}` (authenticated)
- **Returns**: ETF information, holdings, fees

#### Get Trending Stocks
- **GET** `/market/trending/stocks` (authenticated)
- **Returns**: List of top performing stocks

#### Get Trending Cryptocurrencies
- **GET** `/market/trending/crypto` (authenticated)
- **Returns**: List of trending cryptocurrencies

#### Get Financial News
- **GET** `/market/news?limit=20&category={category}` (authenticated)
- **Returns**: List of financial news articles with summaries

#### Get Economic Calendar
- **GET** `/market/economic-calendar?country={country}` (authenticated)
- **Returns**: Upcoming economic events

#### Get Market Heatmap
- **GET** `/market/market-heatmap` (authenticated)
- **Returns**: Market gainers, losers, and active stocks

#### Get Fear & Greed Index
- **GET** `/market/fear-greed-index` (authenticated)
- **Returns**: Current Fear & Greed Index value

### Portfolio

#### Get Portfolio
- **GET** `/portfolio/` (authenticated)
- **Returns**: Portfolio summary with totals

#### Get Holdings
- **GET** `/portfolio/holdings` (authenticated)
- **Returns**: List of all holdings

#### Get Holding
- **GET** `/portfolio/holdings/{holding_id}` (authenticated)
- **Returns**: Specific holding details

#### Get Portfolio Performance
- **GET** `/portfolio/performance?period={period}` (authenticated)
- **Query**: period can be `day`, `week`, `month`, `year`, or `all`
- **Returns**: Performance data for the specified period

#### Get Asset Allocation
- **GET** `/portfolio/asset-allocation` (authenticated)
- **Returns**: Portfolio breakdown by asset type and percentage

### Watchlist

#### Get Watchlists
- **GET** `/watchlist/` (authenticated)
- **Returns**: List of user's watchlists

#### Create Watchlist
- **POST** `/watchlist/` (authenticated)
- **Body**: `{name, description?}`
- **Returns**: Created watchlist

#### Delete Watchlist
- **DELETE** `/watchlist/{watchlist_id}` (authenticated)
- **Returns**: Confirmation message

#### Get Watchlist Items
- **GET** `/watchlist/{watchlist_id}/items` (authenticated)
- **Returns**: Items in the watchlist

#### Add Watchlist Item
- **POST** `/watchlist/{watchlist_id}/items` (authenticated)
- **Body**: `{symbol, asset_type, name, notes?}`
- **Returns**: Created watchlist item

#### Remove Watchlist Item
- **DELETE** `/watchlist/{watchlist_id}/items/{item_id}` (authenticated)
- **Returns**: Confirmation message

### Paper Trading

#### Create Trade
- **POST** `/trades/` (authenticated)
- **Body**: `{symbol, asset_type, trade_type, quantity, price, stop_loss?, take_profit?}`
- **Returns**: Created trade

#### Get Trade
- **GET** `/trades/{trade_id}` (authenticated)
- **Returns**: Trade details

#### Execute Trade
- **POST** `/trades/{trade_id}/execute` (authenticated)
- **Returns**: Executed trade confirmation

#### Cancel Trade
- **POST** `/trades/{trade_id}/cancel` (authenticated)
- **Returns**: Cancellation confirmation

#### Get Trade History
- **GET** `/trades/history` (authenticated)
- **Returns**: List of past trades

### Alerts

#### Get Alerts
- **GET** `/alerts/` (authenticated)
- **Returns**: List of user's price alerts

#### Create Alert
- **POST** `/alerts/` (authenticated)
- **Body**: `{symbol, asset_type, alert_type, trigger_value, notify_email?, notify_push?}`
- **Returns**: Created alert

#### Get Alert
- **GET** `/alerts/{alert_id}` (authenticated)
- **Returns**: Alert details

#### Update Alert
- **PUT** `/alerts/{alert_id}` (authenticated)
- **Body**: `{trigger_value?, alert_type?, notify_email?, notify_push?}`
- **Returns**: Updated alert

#### Delete Alert
- **DELETE** `/alerts/{alert_id}` (authenticated)
- **Returns**: Confirmation message

### Subscriptions

#### Get Subscription Plans
- **GET** `/subscriptions/plans`
- **Returns**: List of available subscription plans

#### Get User Subscription
- **GET** `/subscriptions/me` (authenticated)
- **Returns**: User's current subscription

#### Check License Key
- **GET** `/subscriptions/check-license/{license_key}`
- **Returns**: License validity status

#### Activate License
- **POST** `/subscriptions/activate-license` (authenticated)
- **Body**: `{license_key, device_id}`
- **Returns**: Activation confirmation

### Payments

#### Initiate Payment
- **POST** `/payments/initiate` (authenticated)
- **Body**: `{plan_id, payment_provider, coupon_code?}`
- **Returns**: Payment confirmation and subscription details

#### Get Payment History
- **GET** `/payments/history` (authenticated)
- **Returns**: List of user's payments

#### Get Payment
- **GET** `/payments/{payment_id}` (authenticated)
- **Returns**: Payment details

## Error Responses

Error responses follow this format:
```json
{
  "detail": "Error message",
  "status": "error"
}
```

Common HTTP status codes:
- `200`: OK
- `201`: Created
- `400`: Bad Request
- `401`: Unauthorized
- `402`: Payment Required
- `403`: Forbidden
- `404`: Not Found
- `409`: Conflict
- `429`: Too Many Requests
- `500`: Internal Server Error

## Rate Limiting

API requests are rate limited to prevent abuse:
- Standard: 100 requests per minute
- Premium subscribers: 1000 requests per minute

## Pagination

List endpoints support pagination:
- `?page=1` - Page number (default: 1)
- `?limit=50` - Results per page (default: 30, max: 100)
