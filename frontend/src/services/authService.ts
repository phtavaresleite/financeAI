import api from './api'

export interface User {
  id: number
  username: string
  email: string
  first_name: string
  last_name: string
  cpf?: string
  phone?: string
  business_name?: string
}

export interface AuthResponse {
  user: User
  tokens: {
    access: string
    refresh: string
  }
}

export const authService = {
  async register(data: { username: string; email: string; password: string; password_confirm: string; first_name?: string; last_name?: string }) {
    const response = await api.post<AuthResponse>('/auth/register/', data)
    this.setTokens(response.data.tokens)
    return response.data
  },

  async login(username: string, password: string) {
    const response = await api.post<AuthResponse>('/auth/login/', { username, password })
    this.setTokens(response.data.tokens)
    return response.data
  },

  async me() {
    const response = await api.get<User>('/auth/me/')
    return response.data
  },

  async updateProfile(data: Partial<User>) {
    const response = await api.put<User>('/auth/me/update/', data)
    return response.data
  },

  setTokens(tokens: { access: string; refresh: string }) {
    localStorage.setItem('access_token', tokens.access)
    localStorage.setItem('refresh_token', tokens.refresh)
  },

  logout() {
    localStorage.removeItem('access_token')
    localStorage.removeItem('refresh_token')
  },
}