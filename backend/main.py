# main.py
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from conect import supabase  # Tu archivo de conexión que ya funciona

app = FastAPI()

# ⚠️ MUY IMPORTANTE: Permitir que React (que corre en otro puerto) se comunique con FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción cambialo por la URL de tu React
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Definimos la estructura de datos que esperamos recibir desde React
class GastoSchema(BaseModel):
    Razon: str
    Monto: float

# ESTA ES TU RUTA DE INSERTAR (La funcionalidad que ya tenías lista)
@app.post("/api/gastos")
def guardar_gasto(gasto: GastoSchema):
    try:
        # Convertimos el objeto recibido a un diccionario de Python
        datos_gasto = gasto.model_dump()
        
        # Tu código de Supabase de siempre
        respuesta = supabase.table("gastos").insert(datos_gasto).execute()
        
        return {"status": "success", "message": "Gasto guardado", "data": respuesta.data}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# NUEVA RUTA: Para que React pueda listar los gastos en pantalla si lo deseas
@app.get("/api/gastos")
def obtener_gastos():
    try:
        respuesta = supabase.table("gastos").select("*").execute()
        return respuesta.data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.delete("/api/gastos/{id}")
def borrar_gasto(id: int):
    try:
        respuesta = supabase.table("gastos").delete().eq("id", id).execute()
        if respuesta.data:
            return {"status": "success", "message": "Gasto eliminado", "data": respuesta.data}
        else:
            raise HTTPException(status_code=404, detail="Gasto no encontrado")
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))