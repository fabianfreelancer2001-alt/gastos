from conect import supabase

# 3. Funciones del programa
def ingreso():
    print("Hola por favor ingrese lo siguiente:")
    descripcion = input(" Ingresa el motivo del gasto: ")

    while True:
        try:

            gasto = float(input(" Ingresa el monto del gasto: "))
            break
        except ValueError:
            print("Ingrese un numero valido")
    
    
    print(f" Bien tenemos el siguiente monto: {gasto} en {descripcion}")
    
    # IMPORTANTE: Asegúrate de que "motivo" y "monto" se llamen IGUAL
    # que las columnas que creaste en tu tabla de Supabase web
    return {"Razon": descripcion, "Monto": gasto}

def insertar(datos_gasto):
    
    try:
        # Aquí se usa el cliente 'supabase' que definimos arriba
        respuesta = supabase.table("gastos").insert(datos_gasto).execute()
        print("✅ ¡Gasto insertado correctamente en Supabase!")
        return respuesta
    except Exception as e:
        print(f"❌ No insertó, revisa: {e}")

# 1. Función para pedirle los nuevos datos al usuario
def pedir_actualizacion():
    print("\n--- Modificar un gasto ---")
    id_gasto = input("Ingrese el ID del gasto que quiere modificar: ")
    nuevo_monto = input("Ingrese el nuevo monto: ")
    
    # Retornamos el ID por separado y el diccionario con el formato de Supabase
    # Recuerda que la columna en tu base de datos se llama "Monto"
    return id_gasto, {"Monto": nuevo_monto}


# 2. Función pura que se conecta a Supabase y actualiza
def actualizar(id_gasto, datos_nuevos):
    try:
        # Pasamos el diccionario a .update() y el id a .eq()
        # Asegúrate de que en Supabase tu columna de identificación se llame "id" o "ID"
        respuesta = supabase.table("gastos").update(datos_nuevos).eq("id", id_gasto).execute()
        
        if respuesta.data:
            print(f"✅ Gasto con ID {id_gasto} actualizado con éxito.")
        else:
            print(f"⚠️ No se encontró ningún gasto con el ID {id_gasto}.")
            
        return respuesta
    except Exception as e:
        print(f"❌ Error al actualizar: {e}")

def borrar():

    id_gasto = input("Ingrese el ID del gasto que quiere modificar: ")

    try:
        respuesta=supabase.table("gastos").delete().eq("id",id_gasto).execute()

        if respuesta.data:
            print("Gasto borrado")
        else:
            print("Gasto no borrado")
        
        return respuesta

    except Exception as e:
        print(f"Error al actualizar: {e}")

def tabla():
    try:
        respuesta=supabase.table("gastos").select("*").execute()
        if respuesta.data:
            print(respuesta)
        else:
            print("No puedo mostrar nada")
    except Exception as e:
        print(f"Error : {e}")

def sumar_gastos():
    try:
        # 1. Traemos solo la columna "Monto" de Supabase
        respuesta = supabase.table("gastos").select("Monto").execute()
        
        if respuesta.data:
            # respuesta.data se ve algo así: [{'Monto': 100}, {'Monto': 555}]
            #print("Datos crudos recibidos:", respuesta.data)
            
            # 2. Recorremos la lista y convertimos cada monto a número decimal (float) por seguridad
            # Esto evita errores si en tu base de datos los guardaste como texto
            total_suma = sum(float(fila["Monto"]) for fila in respuesta.data if fila["Monto"] is not None)
            
            print(f"💰 El total acumulado de tus gastos es: {total_suma}")
            return total_suma
        else:
            print("⚠️ No hay gastos registrados para sumar.")
            return 0
         
    except Exception as e:
        print(f"❌ Error al sumar gastos: {e}")
        return 0
    

    


def menu():
    print("\n==============================")
    print("      GESTOR DE GASTOS        ")
    print("==============================")
    print("1. Insertar un gasto")
    print("2. Actualizar un gasto")
    print("3. Borrar un gasto")
    print("4. Mostrar datos")
    print("5. Mostrar Total de gastos")
    print("10. Salir")
    
    opcion = input("\nSeleccione una opción (1-10): ")

    # Este es el "Switch" en Python
    match opcion:
        case "1":
            datos=ingreso()
            insertar(datos)
        case "2":
            id_new,monto_new=pedir_actualizacion()
            actualizar(id_new,monto_new)
        case "3":
            borrar()
        case "4":
            tabla()
        case "5":
            sumar_gastos()
        case "10":
            print("👋 Saliendo del programa. ¡Adiós!")
        case _:  # El guion bajo (_) funciona como el 'default' (si ponen cualquier otra cosa)
            print("❌ Opción inválida. Intente de nuevo.")

# Ejecutamos el menú al iniciar el script
menu()
