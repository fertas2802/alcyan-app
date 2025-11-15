# Alcyan App

Aplicación web segura y escalable desarrollada con Python (FastAPI + Streamlit) conectada a PostgreSQL.

## 🚀 Inicio Rápido

### Prerrequisitos
- Python 3.8+
- PostgreSQL con base de datos "Alcyan"
- Git

### Instalación
```bash
# Clonar repositorio
git clone <tu-repo-url>
cd alcyan-app

# Crear entorno virtual
python -m venv venv
venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno
copy .env.example .env
# Editar .env con tus credenciales
```

### Ejecución Local
```bash
# Backend (Terminal 1)
run_backend.bat

# Frontend (Terminal 2)  
run_frontend.bat
```

## 📁 Estructura del Proyecto
```
Alcyan App/
├── backend/          # API FastAPI
├── frontend/         # Interfaz Streamlit
├── config/           # Configuraciones
├── tests/            # Pruebas
└── Documentacion/    # Documentación técnica
```

## 🛠️ Tecnologías
- **Backend**: FastAPI, SQLAlchemy, PostgreSQL
- **Frontend**: Streamlit
- **Autenticación**: JWT
- **Despliegue**: Docker, AWS/Heroku

## 📖 Documentación
Ver [Documentacion/Documentacion Alcyan.md](Documentacion/Documentacion%20Alcyan.md) para detalles técnicos completos.