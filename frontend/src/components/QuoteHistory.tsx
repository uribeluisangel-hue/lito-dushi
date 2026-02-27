import { Box, Typography, Paper, Table, TableBody, TableCell, TableContainer, TableHead, TableRow, Button } from '@mui/material'
import { useQuery } from '@tanstack/react-query'
import { getQuotes } from '../api'

export default function QuoteHistory() {
  const { data: quotes, isLoading } = useQuery({
    queryKey: ['quotes'],
    queryFn: () => getQuotes({ limit: 50 }),
  })

  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Historial de Cotizaciones
      </Typography>

      <TableContainer component={Paper}>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>#</TableCell>
              <TableCell>Referencia</TableCell>
              <TableCell>Cliente</TableCell>
              <TableCell>Estado</TableCell>
              <TableCell align="right">Total</TableCell>
              <TableCell>Fecha</TableCell>
              <TableCell></TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {isLoading ? (
              <TableRow>
                <TableCell colSpan={7} align="center">Cargando...</TableCell>
              </TableRow>
            ) : quotes?.length === 0 ? (
              <TableRow>
                <TableCell colSpan={7} align="center">No hay cotizaciones guardadas</TableCell>
              </TableRow>
            ) : (
              quotes?.map((quote: any) => (
                <TableRow key={quote.id}>
                  <TableCell>{quote.quote_number}</TableCell>
                  <TableCell>{quote.reference}</TableCell>
                  <TableCell>{quote.client_id || '-'}</TableCell>
                  <TableCell>{quote.status}</TableCell>
                  <TableCell align="right">${quote.total?.toFixed(2)}</TableCell>
                  <TableCell>{new Date(quote.created_at).toLocaleDateString()}</TableCell>
                  <TableCell>
                    <Button size="small" variant="outlined">Ver</Button>
                  </TableCell>
                </TableRow>
              ))
            )}
          </TableBody>
        </Table>
      </TableContainer>
    </Box>
  )
}