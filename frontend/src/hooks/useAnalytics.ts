import { useState, useEffect, useCallback } from 'react'
import { analyticsService, DashboardData, MonthlyData, ForecastData, Anomaly, Insight } from '../services/analyticsService'

export function useDashboard() {
  const [data, setData] = useState<DashboardData | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  const fetchDashboard = useCallback(async () => {
    setLoading(true)
    setError(null)
    try {
      const result = await analyticsService.dashboard()
      setData(result)
    } catch (err) {
      setError('Erro ao carregar dashboard')
    } finally {
      setLoading(false)
    }
  }, [])

  useEffect(() => {
    fetchDashboard()
  }, [fetchDashboard])

  return { data, loading, error, refetch: fetchDashboard }
}

export function useMonthlyData(months = 6) {
  const [data, setData] = useState<MonthlyData[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    analyticsService.monthly(months)
      .then(setData)
      .finally(() => setLoading(false))
  }, [months])

  return { data, loading }
}

export function useForecast() {
  const [data, setData] = useState<ForecastData | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    analyticsService.forecast()
      .then(setData)
      .catch(() => setError('Erro ao carregar previsão'))
      .finally(() => setLoading(false))
  }, [])

  return { data, loading, error }
}

export function useAnomalies() {
  const [data, setData] = useState<Anomaly[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    analyticsService.anomalies()
      .then((res) => setData(res.anomalies))
      .finally(() => setLoading(false))
  }, [])

  return { data, loading }
}

export function useInsights() {
  const [data, setData] = useState<Insight[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    analyticsService.insights()
      .then((res) => setData(res.insights))
      .finally(() => setLoading(false))
  }, [])

  return { data, loading }
}