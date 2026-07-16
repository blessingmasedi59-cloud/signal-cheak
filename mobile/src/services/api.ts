"""API Service for React Native"""
import axios, { AxiosInstance } from 'axios';
import AsyncStorage from '@react-native-async-storage/async-storage';

const API_URL = 'http://localhost:8000/api/v1';

class APIService {
  private api: AxiosInstance;

  constructor() {
    this.api = axios.create({
      baseURL: API_URL,
      headers: {
        'Content-Type': 'application/json',
      },
    });

    // Add token to requests
    this.api.interceptors.request.use(
      async (config) => {
        const token = await AsyncStorage.getItem('access_token');
        if (token) {
          config.headers.Authorization = `Bearer ${token}`;
        }
        return config;
      },
      (error) => Promise.reject(error)
    );

    // Handle token refresh
    this.api.interceptors.response.use(
      (response) => response,
      async (error) => {
        const originalRequest = error.config;
        if (error.response?.status === 401 && !originalRequest._retry) {
          originalRequest._retry = true;
          try {
            const refreshToken = await AsyncStorage.getItem('refresh_token');
            const response = await this.api.post('/auth/refresh-token', {
              refresh_token: refreshToken,
            });
            const { access_token } = response.data;
            await AsyncStorage.setItem('access_token', access_token);
            originalRequest.headers.Authorization = `Bearer ${access_token}`;
            return this.api(originalRequest);
          } catch (refreshError) {
            // Refresh failed, redirect to login
            await AsyncStorage.removeItem('access_token');
            await AsyncStorage.removeItem('refresh_token');
            throw refreshError;
          }
        }
        return Promise.reject(error);
      }
    );
  }

  // Auth endpoints
  async register(data: any) {
    return this.api.post('/auth/register', data);
  }

  async login(email: string, password: string) {
    const response = await this.api.post('/auth/login', { email, password });
    if (response.data.access_token) {
      await AsyncStorage.setItem('access_token', response.data.access_token);
      await AsyncStorage.setItem('refresh_token', response.data.refresh_token);
    }
    return response.data;
  }

  async logout() {
    await AsyncStorage.removeItem('access_token');
    await AsyncStorage.removeItem('refresh_token');
  }

  // Market data endpoints
  async getStockData(symbol: string) {
    return this.api.get(`/market/stocks/${symbol}`);
  }

  async getCryptoData(symbol: string) {
    return this.api.get(`/market/crypto/${symbol}`);
  }

  async getTrendingStocks() {
    return this.api.get('/market/trending/stocks');
  }

  async getTrendingCrypto() {
    return this.api.get('/market/trending/crypto');
  }

  async getFinancialNews(limit = 20) {
    return this.api.get(`/market/news?limit=${limit}`);
  }

  // Portfolio endpoints
  async getPortfolio() {
    return this.api.get('/portfolio/');
  }

  async getHoldings() {
    return this.api.get('/portfolio/holdings');
  }

  async getPortfolioPerformance(period = 'all') {
    return this.api.get(`/portfolio/performance?period=${period}`);
  }

  // Watchlist endpoints
  async getWatchlists() {
    return this.api.get('/watchlist/');
  }

  async createWatchlist(data: any) {
    return this.api.post('/watchlist/', data);
  }

  async getWatchlistItems(watchlistId: number) {
    return this.api.get(`/watchlist/${watchlistId}/items`);
  }

  // Alerts endpoints
  async getAlerts() {
    return this.api.get('/alerts/');
  }

  async createAlert(data: any) {
    return this.api.post('/alerts/', data);
  }

  async deleteAlert(alertId: number) {
    return this.api.delete(`/alerts/${alertId}`);
  }

  // Trading endpoints
  async createTrade(data: any) {
    return this.api.post('/trades/', data);
  }

  async getTrades() {
    return this.api.get('/trades/history');
  }

  // Subscription endpoints
  async getSubscriptionPlans() {
    return this.api.get('/subscriptions/plans');
  }

  async getUserSubscription() {
    return this.api.get('/subscriptions/me');
  }

  // Payment endpoints
  async initiatePayment(data: any) {
    return this.api.post('/payments/initiate', data);
  }
}

export default new APIService();
