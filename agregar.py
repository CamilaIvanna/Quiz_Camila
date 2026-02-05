import json
import os

def guardarEnJson(nombreArchivo, diccionario_obj):
        try:
            global datos_actuales
            datos_actuales=[]
            if os.path.exists(nombreArchivo):
                with open(nombreArchivo, "r", encoding="utf-8") as archivo:
                    contenido = archivo.read()
                    if contenido:
                        try:
                            datos_actuales = json.loads(contenido)
                        except json.JSONDecodeError:
                            print("Advertencia: El archivo JSON estaba corrupto. Se creará uno nuevo.")
                            datos_actuales = []   
            datos_actuales.append(diccionario_obj)
            print(datos_actuales)
            crearActualizarJson(nombreArchivo,"Agregado", datos_actuales)
        except PermissionError:
            print("Error: Permiso denegado en 'contactos.json'.")
        except Exception as e:
            print(f"Error inesperado en JSON: {e}")
        

def crearActualizarJson(nombreArchivo,mensaje, datos_actual):
    print(nombreArchivo)
    try:
        with open(nombreArchivo, "w", encoding="utf-8") as archivo:
                try:
                    json.dump(datos_actual, archivo, indent=4)
                except Exception as e:
                    print(e)
                print(mensaje)
                print("create")
                print(datos_actual)
    except Exception as e:
        print(e)

def agregarProducto():
    nombreProducto= input("Ingresa el nombre del producto a agregar")
    precioProducto=(validar_nums(float,"ingresa el precio del producto"))
    cant=(validar_nums(int,"ingresa la cantidaded de unidades del producto a agregar"))
    nuevoProducto={
        "nombre":nombreProducto,
        "precio":precioProducto,
        "UND disponibles": cant
    }
    return nuevoProducto


def validar_nums(tipo_a_convertir,pregunta,rango=float('inf')):
  while True:
    try:
      respuesta=tipo_a_convertir(input(pregunta))
      if (rango == 0 and respuesta < 0) :
        print("valor no valido(ingresaste un negativo),vuelve a intentarlo")
      else:return respuesta
    except ValueError:print("Igresaste letras, debes ingresar números, vuelve a intentarlo")

