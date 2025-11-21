nombre = input("ingresa tu nombre: ")
precio = float(input("ingresa el precio: "))
cantidad = int(input("ingresa la cantidad: "))

while True:
     product_name = input("ingresa tu producto ")
     if product_name: 
          break 
     else: 
          print("error  vuelve a intentar ") 

while True: 
    try:  # manejo de errores 
        precio = float(input("ingresa el precio ")) # esta vareiable funciona para numeros decimales 
        if precio >= 0: 
             break
        else: 
             print ("error precio incorrecto ")

    except ValueError:
         print ("debe ser un valor entero")


while True: 
    try:  
        cantidad = int(input("ingresa la cantidad ")) # esta variable funciona para numeros enteros 
        if cantidad >= 0: 
             break
        else: 
             print ("error ")

    except ValueError:
         print ("debe ser un valor entero ") # esta variable sirve para imprimir informacion                
               
print(f"producto {product_name}")
print(f"precio {precio}")
print(f"cantidad {cantidad}")

costo_total = precio * cantidad #esta variable guarda el resultado 
print(f"costo total {costo_total}")