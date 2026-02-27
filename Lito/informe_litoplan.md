# Análisis de Ingeniería Inversa - Litoplan 2020 Profesional Alyeri.exe

## Resumen Ejecutivo
El ejecutable analizado corresponde a un sistema de gestión integral para talleres de litografía/impresión, desarrollado en Visual Basic 5/6 con base de datos Microsoft Access. La aplicación abarca módulos de clientes, inventario, precios, presupuestos, órdenes de trabajo, facturación y reportes.

## Metodología
- Extracción de strings con `strings -n 10`.
- Análisis de patrones de texto legible en español/inglés.
- Identificación de DLLs importadas y recursos empaquetados.
- Inferencia de funcionalidad a partir de nombres de archivos y cadenas.

## Hallazgos Principales

### 1. Funcionalidad Principal
- **Gestión de Clientes y Proveedores**: Presencia de `CargaClientes.exe` y referencias a `factura.di_`, `Factura.do_`.
- **Control de Inventario**: Archivos `INVENTAR.MD_`, `precios.md_`, `PRECIOS.RP_`.
- **Cálculo de Precios y Presupuestos**: Plantillas `Presupuesto.xl_`, `PresupuestoOld.xl_`.
- **Órdenes de Trabajo**: `OrdenCorta.xl_`, `OrdenOld.xl_`, `Orden vieja.do_`.
- **Liquidaciones y Facturación**: `Liquidacion.xl_`, `Liquida_Mes.xl_`, `Requisicion.xl_`.
- **Generación de Documentos**: Scripts batch para comprimir/descomprimir `.docx` y `.xlsx` (`CompWord.bat`, `oxmscompress`).
- **Reportes y Exportación**: DLLs específicas para exportar a formatos HTML, RTF, Word, Excel, WKS (Lotus).

### 2. Interfaz de Usuario
- Recursos gráficos: `AFICHE.BM_` (afiches), `ANILLADO.BM_` (anillado).
- DLLs típicas de GUI Windows: `USER32.dll`, `COMCTL32.dll`, `COMDLG32.dll` (cuadros de diálogo).
- Strings de menús/botones en español: `selección` (aparece en strings).

### 3. Formatos de Archivo Manejados
- **Base de datos**: `.mdb` (Access), `.md_` (posiblemente archivos de datos propietarios).
- **Hojas de cálculo**: `.xl_` (plantillas Excel), `.xlsx` (compresión).
- **Documentos de texto**: `.docx`, `.do_`.
- **Reportes**: `.rtf`, `.html`, `.wks`.
- **Plantillas de diseño**: `.di_`, `.di1` (posiblemente diseños de factura).
- **Recursos de imagen**: `.bm_` (bitmaps).

### 4. Capacidades Clave Inferidas
- **Cálculo de costos y precios** basado en inventario.
- **Generación automática de presupuestos** con exportación a Excel.
- **Emisión de facturas** con plantillas personalizables.
- **Gestión de órdenes de producción** (cortas, largas).
- **Control de stock de materiales** (inventario).
- **Liquidación mensual** de trabajos realizados.
- **Exportación de reportes** a múltiples formatos para compartir con clientes.

### 5. Tecnologías Subyacentes
- **Lenguaje**: Visual Basic 5/6 (evidenciado por `VB5StKit.dl_`).
- **Base de datos**: Microsoft Access/Jet (`VBAJet32.dl_`, `litotemp.mdb`).
- **Interfaz**: API Win32 tradicional (no .NET).
- **Empaquetado**: WinRAR SFX (archivo autoextraíble).
- **Exportación**: Librerías propias `U2F*.DL_` para conversión a formatos Office.

## Dominio de la Aplicación
**Litoplan 2020 Profesional** es un sistema de gestión ERP especializado para talleres de litografía e impresión. Sus módulos cubren el flujo completo de trabajo:
1. **Recepción de pedidos** → creación de orden de trabajo.
2. **Cálculo de materiales y costos** → generación de presupuesto.
3. **Producción** → seguimiento de inventario.
4. **Facturación** → emisión de facturas.
5. **Reportes** → análisis de rentabilidad y liquidaciones.

## Implicaciones para Migración a FastAPI/Python
### Arquitectura Propuesta
- **Backend FastAPI**: Exponer endpoints REST para cada entidad (Clientes, Productos, Órdenes, Facturas, Inventario).
- **Base de datos**: PostgreSQL o SQLite para reemplazar Access, con migración de datos existentes.
- **Frontend**: Framework moderno (React/Vue) para replicar la interfaz de escritorio.
- **Generación de documentos**: Usar bibliotecas como `openpyxl` (Excel), `python-docx` (Word), `ReportLab` (PDF).
- **Autenticación y permisos**: JWT o OAuth2.
- **Reportes**: Templates HTML/PDF, exportación a Excel/CSV.

### Módulos a Implementar
1. **Gestión de Clientes** (CRUD, historial de pedidos).
2. **Catálogo de Productos/Servicios** (con precios y materiales).
3. **Módulo de Inventario** (stock, movimientos).
4. **Presupuestos** (cálculo automático basado en reglas).
5. **Órdenes de Trabajo** (estados: pendiente, en producción, finalizado).
6. **Facturación** (generación de facturas en PDF/Word).
7. **Reportes** (ventas, liquidaciones, inventario).

### Consideraciones Técnicas
- La lógica de cálculo de precios puede ser compleja (depende de materiales, tamaños, colores). Debe extraerse de la aplicación original o rediseñarse.
- Los formatos de plantilla (.xl_, .di_) pueden necesitar conversión a templates Jinja2 o Excel.
- La exportación a múltiples formatos puede implementarse con conversores a HTML, RTF, etc.

## Conclusión
Litoplan 2020 es una aplicación de escritorio monolítica con una base de datos Access, que ofrece un conjunto completo de funcionalidades para la gestión de un taller de impresión. La migración a una arquitectura web con FastAPI y Python es viable, requiriendo un análisis detallado de las reglas de negocio y la migración de datos. Se recomienda desarrollar un MVP con los módulos core (clientes, productos, órdenes) y luego iterar hacia funcionalidades avanzadas.

## Strings Representativas (Ejemplos)
- `CargaClientes.exe`
- `INVENTAR.MD_`
- `Presupuesto.xl_`
- `Factura.do_`
- `U2FHTML.DL_`
- `U2FRTF.DL_`
- `VB5StKit.dl_`
- `litotemp.mdb_`
- `selección`
- `CompWord.batmscompress *.docx`