import numpy as np

# Matriz 3x3 que representa fuerzas en cada nodo de la estructura
# Cada valor puede representar una fuerza en Newtons
fuerzas = np.array([
    [10, -5, 0],
    [3, 8, -2],
    [0, -4, 6]
])

# Mostrar la matriz de fuerzas
print("Matriz de fuerzas:")
print(fuerzas)

# Suma de fuerzas por filas (equilibrio en eje horizontal, por ejemplo)
suma_filas = np.sum(fuerzas, axis=1)

# Suma de fuerzas por columnas (equilibrio en eje vertical)
suma_columnas = np.sum(fuerzas, axis=0)

# Mostrar resultados
print("\nSuma de fuerzas por filas (nodos):", suma_filas)
print("Suma de fuerzas por columnas:", suma_columnas)

# En estática, si el sistema está en equilibrio:
# La suma de fuerzas debería ser cercana a cero