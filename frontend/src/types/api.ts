// Tipos para la API de cotización

export interface QuoteItemRequest {
  product_type_id: number
  paper_id?: number
  quantity: number
  pages: number
  width_cm: number
  height_cm: number
  colors_front: number
  colors_back: number
  is_vuelta_bandera: boolean
  laminate_id?: number
}

export interface QuoteRequest {
  client_id?: number
  reference: string
  items: QuoteItemRequest[]
  quantities: number[]
  utility_percentage: number
  commission_percentage: number
}

export interface CostLine {
  formula: string
  name: string
  quantity: number
  unit: string
  unit_price: number
  total: number
  is_fixed: boolean
  is_material: boolean
}

export interface QuoteItemResult {
  quantity: number
  pages: number
  width_cm: number
  height_cm: number
  colors_front: number
  colors_back: number
  is_vuelta_bandera: boolean
  units_per_sheet: number
  orientation: string
  num_forms: number
  production_sheets: number
  waste_sheets: number
  total_sheets: number
  total_plates: number
  total_press_passes: number
  cost_papel: number
  cost_plates: number
  cost_press: number
  cost_ink: number
  cost_finishings: number
  cost_laminate: number
  subtotal: number
  total: number
  unit_price: number
  cost_lines: CostLine[]
}

export interface QuoteOptionResult {
  paper_id: number
  paper_name: string
  units_per_sheet: number
  is_recommended: boolean
  quantities_results: QuoteItemResult[]
}

export interface QuoteCalculateResponse {
  request: QuoteRequest
  options: QuoteOptionResult[]
  recommended_paper_id?: number
}

export interface Paper {
  id: number
  code: string
  name: string
  type: string
  width_cm: number
  height_cm: number
  weight_gr: number
  price_per_sheet: number
}

export interface Press {
  id: number
  name: string
  print_width_cm: number
  print_height_cm: number
}

export interface Ink {
  id: number
  name: string
}

export interface ProductType {
  id: number
  name: string
  category: string
}

export interface Client {
  id: number
  name: string
  company?: string
  email?: string
  phone?: string
}