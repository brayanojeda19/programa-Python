# Función para calcular total y clasificación
def calcular_horas(matriz):
    for persona in matriz:
        nombre = persona[0]
        horas = persona[1:]  # los días

        total = sum(horas)

        if total > 40:
            estado = "Sobretiempo"
        else:
            estado = "Horario Estándar"

        print(f"{nombre} - Total: {total} horas - {estado}")


# MATRIZ DE EJEMPLO (4 recursos)
matriz = [
    ["Juan", 8, 8, 8, 8, 8],
    ["Ana", 9, 8, 9, 8, 9],
    ["Luis", 7, 7, 7, 7, 7],
    ["Marta", 10, 10, 10, 10, 10] 
