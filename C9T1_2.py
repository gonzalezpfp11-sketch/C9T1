import numpy as np

# Crear un volumen 3x3x3 con 3 propiedades: presión, temperatura y velocidad
# Dimensiones: (x, y, z, propiedades)
fluido = np.random.rand(3, 3, 3, 3)

# Crear una copia para actualizar los valores
nuevo_fluido = np.copy(fluido)

# Recorrer cada celda interna (evitamos bordes para simplificar)
for x in range(1, 2):
    for y in range(1, 2):
        for z in range(1, 2):

            # Promedio de vecinos (simulación simple de propagación)
            vecinos = []

            # Recorrer vecinos cercanos
            for dx in [-1, 0, 1]:
                for dy in [-1, 0, 1]:
                    for dz in [-1, 0, 1]:
                        vecinos.append(fluido[x+dx][y+dy][z+dz])

            # Convertir a array para calcular promedio
            vecinos = np.array(vecinos)

            # Actualizar celda con promedio de vecinos
            nuevo_fluido[x][y][z] = np.mean(vecinos, axis=0)

# Mostrar resultado
print("Estado actualizado del fluido (centro):")
print(nuevo_fluido[1][1][1])