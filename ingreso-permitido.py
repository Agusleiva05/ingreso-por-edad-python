#Paso 1: Solicitar al usuario que ingrese la edad del cliente.

edad = int(input("Por favor, ingrese la edad del cliente: "))

#Paso 2: Verificar si la edad ingreada cumple con el requisito para ingresar.

permitido = True if edad >= 18 else False #Ternario
 
#Paso 3: Mostrar al usuario si su cliente puede o no ingresar.

if permitido:
    print("¡Puedes ingresar a la discoteca!")
else:
    print("Lo siento, no cumples con la edad para ingresar a la discoteca")

