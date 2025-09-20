#paso1 solicitar al ususario que ingrese la edad del cliente

edad=int(input("Por favor, ingrese su edad:" ))

#paso2 verificar si la edad ingresada cumple con los requisitos

permitido = True if edad >= 18 else False 

#paso3 mostrar el mensaje al ususario si el cliente puede o no ingresar

if permitido:
    print("¡Puede ingresar a la discoteca!")

else:
    print("Lo sentimos mucho, no puede ingresar a la discoteca siendo menor de edad")













