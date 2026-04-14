#AFXT
# Retroalimentacion 2
# Ejercicio 7

# Introducir el precio del producto con decimales
precio = input("Introduce el precio del producto con dos decimales: ")

# muestre el numero de quetzales y numero de centimos por el precio introducido
print(precio[:precio.find('.')], 'quetzañes y', precio[precio.find('.')+1:], 'centimos.')