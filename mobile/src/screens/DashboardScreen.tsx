"""React Native - Dashboard Screen"""
import React, { useEffect, useState } from 'react';
import {
  View,
  Text,
  StyleSheet,
  ScrollView,
  ActivityIndicator,
  TouchableOpacity,
} from 'react-native';
import { useAppSelector, useAppDispatch } from '../hooks';
import api from '../services/api';

const DashboardScreen = () => {
  const [portfolio, setPortfolio] = useState<any>(null);
  const [loading, setLoading] = useState(true);
  const { user } = useAppSelector((state) => state.auth);

  useEffect(() => {
    fetchPortfolio();
  }, []);

  const fetchPortfolio = async () => {
    try {
      const response = await api.getPortfolio();
      setPortfolio(response.data);
    } catch (error) {
      console.error('Error fetching portfolio:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <View style={styles.container}>
        <ActivityIndicator size="large" color="#D4AF37" />
      </View>
    );
  }

  return (
    <ScrollView style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.greeting}>Welcome back, {user?.full_name}!</Text>
        <Text style={styles.subtext}>Here's your investment overview</Text>
      </View>

      <View style={styles.card}>
        <Text style={styles.cardTitle}>Portfolio Summary</Text>
        <View style={styles.summaryItem}>
          <Text style={styles.label}>Total Value</Text>
          <Text style={styles.amount}>
            ${portfolio?.total_value?.toFixed(2) || '0.00'}
          </Text>
        </View>
        <View style={styles.summaryItem}>
          <Text style={styles.label}>Total Invested</Text>
          <Text style={styles.amount}>
            ${portfolio?.total_invested?.toFixed(2) || '0.00'}
          </Text>
        </View>
        <View style={styles.summaryItem}>
          <Text style={styles.label}>Gains/Losses</Text>
          <Text
            style={[
              styles.amount,
              portfolio?.total_gains >= 0
                ? styles.positive
                : styles.negative,
            ]}
          >
            ${portfolio?.total_gains?.toFixed(2) || '0.00'} (
            {portfolio?.total_gains_percentage?.toFixed(2) || '0.00'}%)
          </Text>
        </View>
      </View>

      <View style={styles.card}>
        <Text style={styles.cardTitle}>Quick Actions</Text>
        <TouchableOpacity style={styles.actionBtn}>
          <Text style={styles.actionBtnText}>Add Holding</Text>
        </TouchableOpacity>
        <TouchableOpacity style={styles.actionBtn}>
          <Text style={styles.actionBtnText}>Create Watchlist</Text>
        </TouchableOpacity>
        <TouchableOpacity style={styles.actionBtn}>
          <Text style={styles.actionBtnText}>Set Price Alert</Text>
        </TouchableOpacity>
      </View>
    </ScrollView>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#000000',
  },
  header: {
    padding: 20,
    borderBottomWidth: 1,
    borderBottomColor: '#333',
  },
  greeting: {
    fontSize: 24,
    fontWeight: 'bold',
    color: '#fff',
    marginBottom: 8,
  },
  subtext: {
    fontSize: 14,
    color: '#888',
  },
  card: {
    backgroundColor: '#1a1a1a',
    margin: 16,
    padding: 16,
    borderRadius: 8,
    borderWidth: 1,
    borderColor: '#333',
  },
  cardTitle: {
    fontSize: 18,
    fontWeight: '600',
    color: '#D4AF37',
    marginBottom: 16,
  },
  summaryItem: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    marginBottom: 12,
    paddingBottom: 12,
    borderBottomWidth: 1,
    borderBottomColor: '#333',
  },
  label: {
    fontSize: 14,
    color: '#888',
  },
  amount: {
    fontSize: 14,
    fontWeight: '600',
    color: '#fff',
  },
  positive: {
    color: '#00cc44',
  },
  negative: {
    color: '#ff3333',
  },
  actionBtn: {
    backgroundColor: '#D4AF37',
    paddingVertical: 12,
    paddingHorizontal: 16,
    borderRadius: 6,
    marginBottom: 12,
  },
  actionBtnText: {
    color: '#000',
    fontWeight: '600',
    textAlign: 'center',
  },
});

export default DashboardScreen;
