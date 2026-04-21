import api from './api'

export interface DashboardData {
  current_balance: number
  total_income_month: number
  total_expense_month: number
  expenses_by_category: Array<{
    category__name: string
    category__color: string
    category__icon: string
    value: number
  }>
  recent_transactions: Array<{
    id: number
    description: string
    amount: number
    type: string
    date: string
    category: string
  }>
}

export interface MonthlyData {
  month: string
  income: number
  expense: number
}

export interface ForecastData {
  forecasts: Array<{
    date: string
    predicted_balance: number
    predicted_daily_net: number
    confidence: number
  }>
  avg_daily_net: number
  current_balance: number
  confidence: number
}

export interface Anomaly {
  transaction_id: number
  description: string
  amount: number
  category: string
  z_score: number
  severity: 'medium' | 'high'
  expected_range: string
  date: string
}

export interface Insight {
  type: string
  title: string
  description: string
  priority: number
  change_percent?: number
}

export const analyticsService = {
  async dashboard() {
    const response = await api.get<DashboardData>('/analytics/dashboard/')
    return response.data
  },

  async monthly(months = 6) {
    const response = await api.get<MonthlyData[]>('/analytics/monthly/', { params: { months } })
    return response.data
  },

  async categories() {
    const response = await api.get('/analytics/categories/')
    return response.data
  },

  async forecast() {
    const response = await api.get<ForecastData>('/ai/forecast/')
    return response.data
  },

  async anomalies() {
    const response = await api.get<{ anomalies: Anomaly[]; count: number }>('/ai/anomalies/')
    return response.data
  },

  async insights() {
    const response = await api.get<{ insights: Insight[]; count: number }>('/ai/insights/')
    return response.data
  },
}