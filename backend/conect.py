import os
from dotenv import load_dotenv
from supabase import create_client, Client

# Cargar las variables del archivo .env
load_dotenv()

# Inicializar las credenciales
url: str = os.getenv("SUPABASE_URL")
key: str = os.getenv("SUPABASE_KEY")

# Crear el cliente de Supabase
supabase: Client = create_client(url, key)

print("⚡ Intentando conectar con Supabase...")

try:
    # Ej. Consultar una tabla que ya tengas creada en tu panel (ej: "usuarios")
    # Si la tabla no tiene datos, devolverá una lista vacía [], pero confirmará la conexión.
    respuesta = supabase.table("gastos").select("*").execute()
    print("✅ ¡Conexión exitosa!")
    print("Datos actuales:", respuesta.data)
except Exception as e:
    print("❌ Error de conexión o la tabla no existe:", e)
