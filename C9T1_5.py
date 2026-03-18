# PUNTOS ORIGINALES (x, y)

puntos = [
    [1, 1],
    [2, 1],
    [2, 2],
    [1, 2]
]

print("Puntos originales:")
for p in puntos:
    print(p)

# TRANSFORMACIÓN: ROTACIÓN
import math

# Ángulo de rotación (45 grados)
angulo = math.pi / 4

# Lista donde guardaremos los nuevos puntos
puntos_rotados = []

# Aplicar la fórmula de rotación a cada punto
for punto in puntos:
    x = punto[0]
    y = punto[1]

    # Fórmulas de rotación en 2D:
    # x' = x*cos(θ) - y*sin(θ)
    # y' = x*sin(θ) + y*cos(θ)
    x_nuevo = x * math.cos(angulo) - y * math.sin(angulo)
    y_nuevo = x * math.sin(angulo) + y * math.cos(angulo)

    # Guardar el nuevo punto
    puntos_rotados.append([x_nuevo, y_nuevo])

# MOSTRAR RESULTADOS
print("\nPuntos después de la rotación:")
for p in puntos_rotados:
    print([round(p[0], 2), round(p[1], 2)])

# OPCIONAL: VISUALIZACIÓN SIMPLE EN TEXTO
print("\nComparación (Original → Rotado):")
for i in range(len(puntos)):
    print(puntos[i], "→", [round(puntos_rotados[i][0], 2), round(puntos_rotados[i][1], 2)])