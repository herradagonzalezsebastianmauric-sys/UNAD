# UNAD ☼
# Fase 5 Ingenieria de Sistemas. 
# Nombre: Sebastian Mauricio Herrada Gonzalez.
# Codigo del curso: 213022
# Grupo: 1062
# Fundamentos de la Programacion.
#  ---Variable---
# Problema 3 ("Arreglos/ Matriz".)
# INVENTARIO DE PRODUCTOS & COMPONENTES DE COMPUTADORAS Stock Minimo o iGUAL.
# Inicio 
print("Bienvenido")
print("INVENTARIO DE COMPONENTES DE COMPUTADORA")

# Cada fila contiene:
# código, producto, stock actual, stock mínimo requerido.
matriz_inventario = [
    ["CPU-01", "CPUs", 8, 10],
    ["GPU-01", "GPUs", 6, 7],
    ["RAM-01", "Memoria RAM", 8, 5],
    ["MB-01", "Motherboards", 7, 9],
    ["PSU-01", "Fuentes de poder", 7, 9],
    ["HDD-01", "Discos duros", 9, 10],
]

# Realizamos el calculo:
    #Se define la función calcular_cantidad_a_pedir, que recibe stock_actual y stock_minimo:
    #Si stock_actual es menor que stock_minimo, calcula y devuelve cuánto falta (stock_minimo - stock_actual).
    #En caso contrario (cuando el stock actual es mayor o igual al mínimo), devuelve 0 porque no hace falta reabastecer.
    # Definimos la función calcular_cantidad_a_pedir para determinar la cantidad de productos a solicitar según el stock actual y el mínimo requerido.

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


print("\n ======INFORME DE REABASTECIMIENTO======= ")

for articulo in matriz_inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_a_pedir = calcular_cantidad_a_pedir(
        stock_actual, stock_minimo
    )

    print(f"{codigo} - {nombre}: solicitar {cantidad_a_pedir} unidades")