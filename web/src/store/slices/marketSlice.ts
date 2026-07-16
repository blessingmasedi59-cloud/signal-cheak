"""Market Redux slice"""
import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';

interface MarketState {
  stocks: any[];
  crypto: any[];
  trending: any[];
  loading: boolean;
  error: string | null;
}

const initialState: MarketState = {
  stocks: [],
  crypto: [],
  trending: [],
  loading: false,
  error: null,
};

export const fetchTrendingStocks = createAsyncThunk(
  'market/fetchTrendingStocks',
  async () => {
    const response = await fetch('/api/v1/market/trending/stocks', {
      headers: { 'Authorization': `Bearer ${localStorage.getItem('access_token')}` },
    });
    if (!response.ok) throw new Error('Failed to fetch');
    return response.json();
  }
);

const marketSlice = createSlice({
  name: 'market',
  initialState,
  reducers: {},
  extraReducers: (builder) => {
    builder
      .addCase(fetchTrendingStocks.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(fetchTrendingStocks.fulfilled, (state, action) => {
        state.loading = false;
        state.trending = action.payload;
      })
      .addCase(fetchTrendingStocks.rejected, (state, action) => {
        state.loading = false;
        state.error = action.error.message || 'Failed to fetch';
      });
  },
});

export default marketSlice.reducer;
