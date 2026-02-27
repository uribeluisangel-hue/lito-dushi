import { Routes, Route, Navigate } from 'react-router-dom'
import { Box, AppBar, Toolbar, Typography, Container, Button } from '@mui/material'
import PrintIcon from '@mui/icons-material/Print'
import QuoteForm from './components/QuoteForm'
import QuoteHistory from './components/QuoteHistory'
import Settings from './components/Settings'

function App() {
  return (
    <Box sx={{ flexGrow: 1, minHeight: '100vh', bgcolor: '#f5f5f5' }}>
      <AppBar position="static">
        <Toolbar>
          <PrintIcon sx={{ mr: 2 }} />
          <Typography variant="h6" component="div" sx={{ flexGrow: 1 }}>
            Litho - Cotización de Imprenta
          </Typography>
          <Button color="inherit" href="/">
            Nueva Cotización
          </Button>
          <Button color="inherit" href="/history">
            Historial
          </Button>
          <Button color="inherit" href="/settings">
            Configuración
          </Button>
        </Toolbar>
      </AppBar>
      
      <Container maxWidth="lg" sx={{ mt: 4, pb: 4 }}>
        <Routes>
          <Route path="/" element={<QuoteForm />} />
          <Route path="/history" element={<QuoteHistory />} />
          <Route path="/settings" element={<Settings />} />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </Container>
    </Box>
  )
}

export default App