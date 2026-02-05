from agregar import *
from cargar import *
from guardar import *
import sys

def menu():
    while True:
        try:
            leerArchivoJson()
            print("\n=== GESTION DE INVENTARIO TECHSTORE ===")
            print("1. Agregar un producto al inventario.")
            print("2. Actualizar stock del inventario.")
            print("3. Mostrar inventario.")
            print("4. Salir")
            
            opcion = input("Elige una opción: ")

            if opcion == "1":
                agregarProducto()
            elif opcion == "2":
                actualizar_stock()
            elif opcion=="3":
                leerArchivoJson()
            elif opcion == "4":
                print("Hasta una próxima")
                break
            else:
                print("Opción inválida. Intente de nuevo.")
        
        except KeyboardInterrupt:
            print("\n\nSaliendo forzosamente...")
            sys.exit() 
        except Exception as e:
            print(f"Ocurrió un error inesperado en el menú: {e}")




