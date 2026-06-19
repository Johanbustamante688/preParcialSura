#Necesito crear un programa en python que me permita registrar 5 prendas de vestir

'''producto_Uno=input("Digita el nombre del producto ")
producto_Dos=input("Digita el nombre del producto ")
producto_Tres=input("Digita el nombre del producto ")
producto_Cuatro=input("Digita el nombre del producto ")
producto_Cinco=input("Digita el nombre del producto ")
print(f"Los productos ingresados fueron: {producto_Uno}, {producto_Dos}, {producto_Tres}, {producto_Cuatro}, {producto_Cinco}")'''

marca_Uno=input("Digita la marca: ")
marca_Dos=input("Digita la marca: ")
marca_Tres=input("Digita la marca: ")
print(f"Las marcas ingresadas fueron: {marca_Uno}, {marca_Dos}, {marca_Tres} ")


#Tuplas Listas inmutables


#Necesito crear 1000000 de prendas que tengan
#Id
#tipo
#marca
#precio
#estado
import random

prendas=[]
for i in range(100):
    prenda={
        "id":random.randint(1,1oo),
        "tipo":random.choice(("Camiseta",))
        "marca":input("Digita la marca de la prenda: "),
        "precio":int(input("Digita el precio de la prenda: ")),
        "estado":input("Digita el estado de la prenda: ")
    }
    prendas.append(prenda)
print(prendas)