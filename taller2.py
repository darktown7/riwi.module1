#validacion de datos 
from os import system
# lista donde se agregan los productos  
def limpiar():
    system('clear')
inventario = []


# funciones
def programa ():
    while True: 
        MostrarMenu() 
        try:
            opcion = int(input("seleccione una opcion: "))
            if opcion == 1:   
                try:
                    nom = input("ingrese nombre del producto") 
                    price = int(input("ingrese precio del producto (ingresa solo numeros)")) 
                    amount = int(input("ingresa la cantidad que quieres comprar (ingresa solo numeros)")) 
                    agregarProductos(nom, price, amount)
                except ValueError: 
                    print("precio y cantidad deben ser valores numericos") 
            elif opcion == 2:  
                    limpiar()
                    if  inventario == []:
                        print("inventario se encuentra vacio") 
                        
                    else:
                        print(inventario)   
            elif opcion == 3:    
                limpiar()
                if not inventario:
                    print("no hay elementos para calcular") 
                else:    
                    costoTotal = 0
                    for producto in inventario: 
                        costoTotal += producto["precio"] * producto["cantidad"] 
                    print(f"el costo total del inventario es de {costoTotal}")
            elif opcion == 4:
                print("saliste del sistema")
                break
        except ValueError:
            print(" debes seleccionar una opcion valida ( solo numeros): ")



def MostrarMenu():
    print("==== MENU PRINCIPAL ====")
    print("1. agregar producto: ")
    print("2. mostrar inventario: ")
    print("3. calcular estadistica: ")
    print("4. salir")
    print("===============\n")  

    # elif opcion == "2":
    #     MostrarInventario()
    # elif opcion == "3":
    #     CalcularEstadisticas()
    # elif opcion == "4":
    #     print(" has terminado el proceso: ¡adios! ")
    # else:
    #     print(" opcion incorrecta. intenta neuvamente. \n")

#  BUCLE PRINCIPAL DEL SISTEMA  

def agregarProductos(nombre, precio, cantidad):
    producto = {
        "nombre" : str(nombre), 
        "precio": int(precio), 
        "cantidad": int(cantidad)
    }  
    inventario.append(producto)



programa()
