import numpy as np

# Simulación de volumen 3D (por ejemplo intensidad de píxeles)
volumen = np.random.randint(0, 256, (3, 3, 3))

# Crear copia para el volumen suavizado
suavizado = np.copy(volumen)

# Aplicar filtro de promedio (media)
for z in range(1, 2):
    for i in range(1, 2):
        for j in range(1, 2):

            vecinos = []

            # Recorrer vecinos cercanos
            for dz in [-1, 0, 1]:
                for dx in [-1, 0, 1]:
                    for dy in [-1, 0, 1]:
                        vecinos.append(volumen[z+dz][i+dx][j+dy])

            # Calcular promedio
            suavizado[z][i][j] = int(np.mean(vecinos))

# Mostrar resultados
print("Volumen original:")
print(volumen)

print("\nVolumen suavizado:")
print(suavizado)