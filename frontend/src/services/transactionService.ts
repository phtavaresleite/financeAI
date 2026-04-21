import api from './api'

export interface Transaction {
  id: number
  description: string
  amount: number
  type: 'income' | 'expense'
  type_display: string
  status: 'pending' | 'paid' | 'cancelled'
  status_display: string
  date: string
  due_date?: string
  notes?: string
  category?: number
  category_detail?: Category
  created_at: string
  updated_at: string
}

export interface Category {
  id: number
  name: string
  type: 'income' | 'expense'
  type_display: string
  color: string
  icon: string
  is_active: boolean
  transaction_count: number
}

export interface TransactionSummary {
  total_income: number
  total_expense: number
  net_balance: number
  transaction_count: number
  by_category: Array<{
    category__name: string
    category__color: string
    type: string
    total: number
  }>
}

export const transactionService = {
  async list(params?: Record<string, string>) {
    const response = await api.get<{ results: Transaction[] }>('/transactions/', { params })
    return response.data.results
  },

  async create(data: Omit<Transaction, 'id' | 'created_at' | 'updated_at' | 'type_display' | 'status_display'>) {
    const response = await api.post<Transaction>('/transactions/', data)
    return response.data
  },

  async update(id: number, data: Partial<Transaction>) {
    const response = await api.put<Transaction>(`/transactions/${id}/`, data)
    return response.data
  },

  async delete(id: number) {
    await api.delete(`/transactions/${id}/`)
  },

  async summary(start_date?: string, end_date?: string) {
    const response = await api.get<TransactionSummary>('/transactions/summary/', { params: { start_date, end_date } })
    return response.data
  },

  async monthly(months = 6) {
    const response = await api.get('/transactions/monthly/', { params: { months } })
    return response.data
  },

  async balance() {
    const response = await api.get('/transactions/balance/')
    return response.data
  },

  async categories() {
    const response = await api.get<{ results: Category[] }>('/categories/')
    return response.data.results
  },

  async createCategory(data: Omit<Category, 'id' | 'transaction_count'>) {
    const response = await api.post<Category>('/categories/', data)
    return response.data
  },

  async deleteCategory(id: number) {
    await api.delete(`/categories/${id}/`)
  },
}