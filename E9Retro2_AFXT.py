#AFXT
# Retroalimentacion 2
# Ejercicio 9

# Preguntar los productos de una cesta de la compra
cesta = input("Introduce los productos de la cesa de la compra separados por comas")
# Mostrar por pantalla cada uno de los productos en una linea distinta
print('\n'.join(cesta.split(',')))