#AFXT
# Retroalimentacion 2
# Ejercicio 6

# Ingresar un correo electronico
email = input("Introduce tu correo electrónico: ")

# Muestre el correo electronico con el mismo nombre pero con dominio edu.gt
print(email[:email.find('@')] + '@edu.gt')