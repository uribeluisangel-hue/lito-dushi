import { useState } from 'react'
import { 
  Box, 
  Paper, 
  Typography, 
  TextField, 
  Button, 
  Grid, 
  MenuItem, 
  Select, 
  FormControl, 
  InputLabel,
  Divider,
  Alert,
  CircularProgress,
  Card,
  CardContent,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow
} from '@mui/material'
import { useQuery } from '@tanstack/react-query'
import { calculateQuote, getProductTypes } from '../api'
import type { QuoteRequest, QuoteCalculateResponse, ProductType } from '../types/api'

export default function QuoteForm() {
  const [formData, setFormData] = useState({
    reference: '',
    productType: '',
    pages: 32,
    width: 21.6,
    height: 27.9,
    colorsFront: 4,
    colorsBack: 4,
    isVueltaBandera: false,
    quantities: '1000',
    utility: 30,
    commission: 5,
  })

  const [result, setResult] = useState<QuoteCalculateResponse | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  // Cargar tipos de producto
  const { data: productTypes } = useQuery({
    queryKey: ['productTypes'],
    queryFn: getProductTypes,
    retry: false,
  })

  const handleCalculate = async () => {
    setLoading(true)
    setError('')
    setResult(null)

    try {
      const quantities = formData.quantities.split(',').map(q => parseInt(q.trim())).filter(q => !isNaN(q))
      
      const request: QuoteRequest = {
        reference: formData.reference || 'Cotización sin referencia',
        items: [
          {
            product_type_id: parseInt(formData.productType) || 1,
            quantity: quantities[0] || 1000,
            pages: formData.pages,
            width_cm: formData.width,
            height_cm: formData.height,
            colors_front: formData.colorsFront,
            colors_back: formData.colorsBack,
            is_vuelta_bandera: formData.isVueltaBandera,
          }
        ],
        quantities: quantities.length > 0 ? quantities : [1000],
        utility_percentage: formData.utility,
        commission_percentage: formData.commission,
      }

      const response = await calculateQuote(request)
      setResult(response)
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Error al calcular cotización')
    } finally {
      setLoading(false)
    }
  }

  const recommendedOption = result?.options.find(o => o.is_recommended)

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Nueva Cotización
      </Typography>

      <Grid container spacing={3}>
        {/* Formulario */}
        <Grid item xs={12} md={6}>
          <Paper sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom>
              Especificaciones del Trabajo
            </Typography>
            
            <Grid container spacing={2}>
              <Grid item xs={12}>
                <TextField
                  fullWidth
                  label="Referencia"
                  value={formData.reference}
                  onChange={(e) => setFormData({...formData, reference: e.target.value})}
                />
              </Grid>

              <Grid item xs={12}>
                <FormControl fullWidth>
                  <InputLabel>Tipo de Producto</InputLabel>
                  <Select
                    value={formData.productType}
                    label="Tipo de Producto"
                    onChange={(e) => setFormData({...formData, productType: e.target.value})}
                  >
                    {productTypes?.map((pt: ProductType) => (
                      <MenuItem key={pt.id} value={pt.id}>{pt.name}</MenuItem>
                    ))}
                  </Select>
                </FormControl>
              </Grid>

              <Grid item xs={6}>
                <TextField
                  fullWidth
                  type="number"
                  label="Páginas"
                  value={formData.pages}
                  onChange={(e) => setFormData({...formData, pages: parseInt(e.target.value) || 1})}
                />
              </Grid>

              <Grid item xs={6}>
                <TextField
                  fullWidth
                  label="Cantidades (separadas por coma)"
                  value={formData.quantities}
                  onChange={(e) => setFormData({...formData, quantities: e.target.value})}
                  placeholder="1000, 2000, 5000"
                />
              </Grid>

              <Grid item xs={6}>
                <TextField
                  fullWidth
                  type="number"
                  label="Ancho (cm)"
                  value={formData.width}
                  onChange={(e) => setFormData({...formData, width: parseFloat(e.target.value) || 0})}
                />
              </Grid>

              <Grid item xs={6}>
                <TextField
                  fullWidth
                  type="number"
                  label="Alto (cm)"
                  value={formData.height}
                  onChange={(e) => setFormData({...formData, height: parseFloat(e.target.value) || 0})}
                />
              </Grid>

              <Grid item xs={6}>
                <TextField
                  fullWidth
                  type="number"
                  label="Colores Frente"
                  value={formData.colorsFront}
                  onChange={(e) => setFormData({...formData, colorsFront: parseInt(e.target.value) || 0})}
                />
              </Grid>

              <Grid item xs={6}>
                <TextField
                  fullWidth
                  type="number"
                  label="Colores Reverso"
                  value={formData.colorsBack}
                  onChange={(e) => setFormData({...formData, colorsBack: parseInt(e.target.value) || 0})}
                />
              </Grid>

              <Grid item xs={12}>
                <FormControl fullWidth>
                  <InputLabel>Utilidad %</InputLabel>
                  <Select
                    value={formData.utility}
                    label="Utilidad %"
                    onChange={(e) => setFormData({...formData, utility: e.target.value as number})}
                  >
                    <MenuItem value={0}>0%</MenuItem>
                    <MenuItem value={15}>15%</MenuItem>
                    <MenuItem value={20}>20%</MenuItem>
                    <MenuItem value={25}>25%</MenuItem>
                    <MenuItem value={30}>30%</MenuItem>
                    <MenuItem value={35}>35%</MenuItem>
                    <MenuItem value={40}>40%</MenuItem>
                  </Select>
                </FormControl>
              </Grid>

              <Grid item xs={12}>
                <Button 
                  variant="contained" 
                  size="large" 
                  fullWidth
                  onClick={handleCalculate}
                  disabled={loading}
                  startIcon={loading && <CircularProgress size={20} />}
                >
                  {loading ? 'Calculando...' : 'Calcular Cotización'}
                </Button>
              </Grid>
            </Grid>
          </Paper>
        </Grid>

        {/* Resultados */}
        <Grid item xs={12} md={6}>
          {error && (
            <Alert severity="error" sx={{ mb: 2 }}>
              {error}
            </Alert>
          )}

          {result && recommendedOption && (
            <Box>
              <Alert severity="success" sx={{ mb: 2 }}>
                ✅ Mejor opción: <strong>{recommendedOption.paper_name}</strong>
              </Alert>

              {recommendedOption.quantities_results.map((qr, idx) => (
                <Card key={idx} sx={{ mb: 2 }}>
                  <CardContent>
                    <Typography variant="h6" gutterBottom>
                      {qr.quantity} copias
                    </Typography>
                    
                    <Grid container spacing={2}>
                      <Grid item xs={6}>
                        <Typography variant="body2" color="text.secondary">
                          Cabida
                        </Typography>
                        <Typography variant="h6">
                          {qr.units_per_sheet} pág/pliego
                        </Typography>
                      </Grid>
                      <Grid item xs={6}>
                        <Typography variant="body2" color="text.secondary">
                          Formas
                        </Typography>
                        <Typography variant="h6">
                          {qr.num_forms}
                        </Typography>
                      </Grid>
                      <Grid item xs={6}>
                        <Typography variant="body2" color="text.secondary">
                          Pliegos Totales
                        </Typography>
                        <Typography variant="h6">
                          {qr.total_sheets}
                        </Typography>
                      </Grid>
                      <Grid item xs={6}>
                        <Typography variant="body2" color="text.secondary">
                          Planchas
                        </Typography>
                        <Typography variant="h6">
                          {qr.total_plates}
                        </Typography>
                      </Grid>
                    </Grid>

                    <Divider sx={{ my: 2 }} />

                    <TableContainer>
                      <Table size="small">
                        <TableHead>
                          <TableRow>
                            <TableCell>Concepto</TableCell>
                            <TableCell align="right">Cantidad</TableCell>
                            <TableCell align="right">Precio Unit.</TableCell>
                            <TableCell align="right">Total</TableCell>
                          </TableRow>
                        </TableHead>
                        <TableBody>
                          {qr.cost_lines.map((line, i) => (
                            <TableRow key={i}>
                              <TableCell>{line.name}</TableCell>
                              <TableCell align="right">{line.quantity?.toFixed(2)} {line.unit}</TableCell>
                              <TableCell align="right">${line.unit_price?.toFixed(2)}</TableCell>
                              <TableCell align="right">${line.total?.toFixed(2)}</TableCell>
                            </TableRow>
                          ))}
                        </TableBody>
                      </Table>
                    </TableContainer>

                    <Divider sx={{ my: 2 }} />

                    <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                      <Typography variant="h5">
                        Total: ${qr.total?.toFixed(2)}
                      </Typography>
                      <Typography variant="h6" color="primary">
                        Unitario: ${qr.unit_price?.toFixed(4)}
                      </Typography>
                    </Box>
                  </CardContent>
                </Card>
              ))}
            </Box>
          )}

          {!result && !loading && !error && (
            <Paper sx={{ p: 4, textAlign: 'center' }}>
              <Typography variant="body1" color="text.secondary">
                Llena el formulario y presiona "Calcular Cotización" para ver los resultados
              </Typography>
            </Paper>
          )}
        </Grid>
      </Grid>
    </Box>
  )
}