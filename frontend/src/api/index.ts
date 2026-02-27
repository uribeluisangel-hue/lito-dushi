import axios from 'axios'
import type { 
  QuoteRequest, 
  QuoteCalculateResponse,
  Paper,
  ProductType,
  Client 
} from '../types/api'

const api = axios.create({
  baseURL: '/api/v1',
  headers: {
    'Content-Type': 'application/json',
  },
})

// Cotizaciones
export const calculateQuote = async (data: QuoteRequest): Promise<QuoteCalculateResponse> => {
  const response = await api.post<QuoteCalculateResponse>('/quotes/calculate', data)
  return response.data
}

export const saveQuote = async (data: any) => {
  const response = await api.post('/quotes/', data)
  return response.data
}

export const getQuotes = async (params?: { status?: string; skip?: number; limit?: number }) => {
  const response = await api.get('/quotes/', { params })
  return response.data
}

export const getQuote = async (id: number) => {
  const response = await api.get(`/quotes/${id}`)
  return response.data
}

// Catálogos
export const getPapers = async (): Promise<Paper[]> => {
  const response = await api.get<Paper[]>('/papers/')
  return response.data
}

export const getProductTypes = async (): Promise<ProductType[]> => {
  const response = await api.get<ProductType[]>('/products/')
  return response.data
}

export const getClients = async (): Promise<Client[]> => {
  const response = await api.get<Client[]>('/clients/')
  return response.data
}

export const createClient = async (data: Partial<Client>) => {
  const response = await api.post('/clients/', data)
  return response.data
}

export default api