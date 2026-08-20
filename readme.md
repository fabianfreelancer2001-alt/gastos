# 💰 Gestor de Gastos - Full Stack App

Aplicación web para registrar, listar y eliminar gastos usando **React (Next.js)** en el frontend y **FastAPI** en el backend, con **Supabase** como base de datos.

## 🚀 Tecnologías

- **Frontend**: React, Next.js, Tailwind CSS
- **Backend**: FastAPI, Python, Supabase (PostgreSQL)
- **Despliegue**: (pendiente)

## 📦 Características

- ✅ Listar gastos en tiempo real
- ✅ Agregar nuevos gastos
- ✅ Eliminar gastos con confirmación
- ✅ Interfaz moderna y responsive
- ✅ Comunicación API REST entre frontend y backend

## 🛠️ Instalación local

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
pip install -r requirements.txt
# Configurar variables de entorno en .env
uvicorn main:app --reload