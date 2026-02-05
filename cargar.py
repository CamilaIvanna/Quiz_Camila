from agregar import *
def leerArchivoJson(nombreArchivo):
    try:
        with open(nombreArchivo, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)
    except FileNotFoundError:
        print("El archivo .json aún no existe.")
        print("Creando archivo JSON")
        crearActualizarJson("inventario.json",f"Se ha creado {nombreArchivo} correctamente")

    except json.JSONDecodeError:
        print("Error: El archivo JSON tiene un formato inválido o está corrupto.")
    except Exception as e:
        print(f"Error leyendo JSON: {e}")

    print(datos)

