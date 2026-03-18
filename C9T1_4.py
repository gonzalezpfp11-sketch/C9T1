# Matriz 5x5: filas = momentos en el tiempo, columnas = sensores
datos = [
    [22, 25, 24, 23, 26],
    [21, 24, 23, 22, 25],
    [23, 26, 25, 24, 27],
    [22, 25, 24, 23, 26],
    [24, 27, 26, 25, 28]
]

print("Datos de sensores:")
for fila in datos:
    print(fila)

# PROMEDIO POR SENSOR (columnas)

promedio_sensores = []

for j in range(5):  # recorrer columnas
    suma = 0
    for i in range(5):  # recorrer filas
        suma += datos[i][j]
    promedio_sensores.append(suma / 5)

# DESVIACIÓN ESTÁNDAR POR SENSOR
import math

desv_sensores = []

for j in range(5):
    suma = 0
    
    # calcular promedio primero
    for i in range(5):
        suma += datos[i][j]
    promedio = suma / 5

    # calcular varianza
    suma_cuadrados = 0
    for i in range(5):
        suma_cuadrados += (datos[i][j] - promedio) ** 2
    
    varianza = suma_cuadrados / 5
    desviacion = math.sqrt(varianza)

    desv_sensores.append(desviacion)

# PROMEDIO POR TIEMPO (filas)

promedio_tiempo = []

for fila in datos:
    promedio_tiempo.append(sum(fila) / 5)

# RESULTADOS
print("\nPromedio por sensor:", promedio_sensores)
print("Desviación estándar por sensor:", desv_sensores)
print("Promedio por tiempo:", promedio_tiempo)