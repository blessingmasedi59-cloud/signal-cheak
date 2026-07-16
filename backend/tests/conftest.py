pytest==7.4.3
pytest-asyncio==0.21.1
pytest-cov==4.1.0
pytest-mock==3.12.0

def test_user_registration(client):
    """Test user registration endpoint"""
    response = client.post("/api/v1/auth/register", json={
        "email": "test@example.com",
        "username": "testuser",
        "full_name": "Test User",
        "password": "securepassword123"
    })
    assert response.status_code == 201
    assert response.json()["email"] == "test@example.com"

def test_user_login(client, registered_user):
    """Test user login endpoint"""
    response = client.post("/api/v1/auth/login", json={
        "email": "test@example.com",
        "password": "securepassword123"
    })
    assert response.status_code == 200
    assert "access_token" in response.json()
    assert "refresh_token" in response.json()

def test_get_portfolio(client, authenticated_user):
    """Test getting user portfolio"""
    response = client.get(
        "/api/v1/portfolio/",
        headers={"Authorization": f"Bearer {authenticated_user['token']}"}
    )
    assert response.status_code == 200
    assert "total_value" in response.json()

def test_create_alert(client, authenticated_user):
    """Test creating a price alert"""
    response = client.post(
        "/api/v1/alerts/",
        json={
            "symbol": "AAPL",
            "asset_type": "stock",
            "alert_type": "price_above",
            "trigger_value": 150.0
        },
        headers={"Authorization": f"Bearer {authenticated_user['token']}"}
    )
    assert response.status_code == 201
    assert response.json()["symbol"] == "AAPL"
