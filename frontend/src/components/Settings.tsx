import { Box, Typography, Paper, Grid, TextField, Button, Divider } from '@mui/material'

export default function Settings() {
  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Configuración
      </Typography>

      <Grid container spacing={3}>
        <Grid item xs={12} md={6}>
          <Paper sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom>
              Prensa
            </Typography>
            <Typography variant="body2" color="text.secondary" paragraph>
              Heidelberg Speedmaster 72x102
            </Typography>
            <Divider sx={{ my: 2 }} />
            
            <Typography variant="h6" gutterBottom>
              Parámetros de Impresión
            </Typography>
            <Grid container spacing={2}>
              <Grid item xs={6}>
                <TextField fullWidth label="Precio/Millar" defaultValue={4500} type="number" />
              </Grid>
              <Grid item xs={6}>
                <TextField fullWidth label="Precio/Plancha" defaultValue={300} type="number" />
              </Grid>
              <Grid item xs={6}>
                <TextField fullWidth label="Merma Mínima" defaultValue={150} type="number" />
              </Grid>
              <Grid item xs={6}>
                <TextField fullWidth label="% Merma" defaultValue={10} type="number" />
              </Grid>
            </Grid>
          </Paper>
        </Grid>

        <Grid item xs={12} md={6}>
          <Paper sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom>
              Tinta
            </Typography>
            <Typography variant="body2" color="text.secondary" paragraph>
              Tinta Policromía CMYK
            </Typography>
            <Grid container spacing={2}>
              <Grid item xs={6}>
                <TextField fullWidth label="Precio/Kg" defaultValue={320} type="number" />
              </Grid>
              <Grid item xs={6}>
                <TextField fullWidth label="Consumo Kg/Millar" defaultValue={1.0} type="number" />
              </Grid>
            </Grid>
            <Divider sx={{ my: 2 }} />
            
            <Button variant="contained">
              Guardar Cambios
            </Button>
          </Paper>
        </Grid>
      </Grid>
    </Box>
  )
}