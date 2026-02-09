# Instrucciones para Subir el Proyecto a GitHub

## 📋 Preparativos Previos

### **1. Verificar que tienes Git instalado**
```bash
git --version
```
Debería mostrar algo como: `git version 2.x.x`

### **2. Tener cuenta en GitHub**
- Ve a [github.com](https://github.com)
- Inicia sesión o crea una cuenta

### **3. Crear un nuevo repositorio**
- En GitHub, haz clic en "New" o "Nuevo repositorio"
- Nombre: `cotizador-editorial` (o el nombre que prefieras)
- Descripción: `Módulo de cotización para imprenta editorial`
- Privacidad: Público o Privado (según prefieras)
- **NO** marques "Initialize with README" (lo haremos manualmente)
- Haz clic en "Create repository"

## 🚀 Comandos para Subir el Proyecto

### **Paso 1: Inicializar el repositorio local**

Abre la terminal en la carpeta del proyecto (`/Users/luisuribe/Desktop/Litho`) y ejecuta:

```bash
# Inicializar repositorio git
git init

# Agregar todos los archivos al staging area
git add .

# Hacer el primer commit
git commit -m "Initial commit: Análisis completo del cotizador editorial

- Análisis del manual LitoPlan (47 páginas)
- Memory Bank con 5 documentos de contexto
- Análisis de PDF de precios de papel (51 productos)
- Diseño de base de datos PostgreSQL
- Script SQL completo con inserts de papeles
- Corrección de concepto de placas (crítico)"
```

### **Paso 2: Conectar con GitHub**

Después de crear el repositorio en GitHub, ejecuta los comandos que GitHub te muestra. Serán algo como:

```bash
# Conectar tu repositorio local con GitHub
# (Reemplaza TU_USUARIO con tu nombre de usuario de GitHub)
git remote add origin https://github.com/TU_USUARIO/cotizador-editorial.git

# Verificar la conexión
git remote -v
```

### **Paso 3: Subir los archivos**

```bash
# Subir al repositorio remoto
git push -u origin main

# Si usas "master" en lugar de "main":
git push -u origin master
```

### **Paso 4: Verificar la subida**

Ve a tu repositorio en GitHub y verifica que todos los archivos están presentes:
- `.memory-bank/` (5 archivos markdown)
- `database/papers_data.sql`
- `ListaContado_30ene2026.pdf`
- `manual_litoplan_14.pdf`
- `.gitignore`

## 🔧 Solución de Problemas Comunes

### **Error: "main" no existe**

Si GitHub usa "main" pero tu repositorio local usa "master":

```bash
# Renombrar la rama local a main
git branch -M main

# Intentar el push de nuevo
git push -u origin main
```

### **Error: Autenticación**

Si te pide usuario y contraseña:

1. **Usa un token de acceso personal (recomendado)**:
   - Ve a GitHub > Settings > Developer settings > Personal access tokens
   - Genera un nuevo token (classic) con permisos de repo
   - Usa el token como contraseña cuando te lo pida

2. **O usa SSH (más seguro a largo plazo)**:
   - Genera una clave SSH: `ssh-keygen -t ed25519 -C "tu_email@example.com"`
   - Añade la clave a GitHub: Settings > SSH and GPG keys
   - Cambia la URL remota: `git remote set-url origin git@github.com:TU_USUARIO/cotizador-editorial.git`

### **Error: "remote origin already exists"**

```bash
# Eliminar el remoto existente
git remote remove origin

# Añadir el remoto correcto
git remote add origin https://github.com/TU_USUARIO/cotizador-editorial.git
```

## 📦 Estructura del Repositorio en GitHub

Después de subir, tu repositorio debería verse así:

```
cotizador-editorial/
├── .memory-bank/
│   ├── product-context.md
│   ├── active-context.md
│   ├── tech-decisions.md
│   ├── placas-concepto.md
│   └── paper-analysis.md
├── database/
│   └── papers_data.sql
├── ListaContado_30ene2026.pdf
├── manual_litoplan_14.pdf
└── .gitignore
```

## 📝 Próximos Pasos Después de Subir

Una vez que el proyecto esté en GitHub, en tu próxima sesión podrás:

1. **Clonar el repositorio** en tu otro equipo:
   ```bash
   git clone https://github.com/TU_USUARIO/cotizador-editorial.git
   cd cotizador-editorial
   ```

2. **Continuar con el desarrollo**:
   - Crear la base de datos PostgreSQL
   - Ejecutar el script SQL
   - Desarrollar la API con FastAPI
   - Crear el frontend con React

3. **Hacer commits periódicos**:
   ```bash
   git add .
   git commit -m "Descripción de los cambios"
   git push origin main
   ```

## ⚠️ Notas Importantes

- **El archivo `.gitignore`** ya está creado y excluye archivos innecesarios (venv, node_modules, .env, etc.)
- **Los PDFs** están incluidos para referencia futura
- **El Memory Bank** contiene toda la información contextual para continuar el proyecto
- **El script SQL** está listo para ejecutarse en PostgreSQL

## 🎯 Resumen de Comandos

Copia y pega estos comandos en orden:

```bash
# 1. Inicializar
git init

# 2. Añadir archivos
git add .

# 3. Hacer commit
git commit -m "Initial commit: Análisis completo del cotizador editorial"

# 4. Añadir remoto (reemplaza TU_USUARIO)
git remote add origin https://github.com/TU_USUARIO/cotizador-editorial.git

# 5. Subir a GitHub
git push -u origin main
```

**¡Listo!** Tu proyecto estará disponible en GitHub y podrás continuar trabajando desde cualquier equipo.

---

**Última actualización**: 2026-02-09
**Estado**: Instrucciones listas para ejecutar