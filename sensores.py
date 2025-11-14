import random

# direcciones de viento posibles
DIRECCIONES_VIENTO = ["N", "NO", "O", "SO", "S", "SE", "E", "NE"]


# generar una lectura simulada de la estación
def generar_lectura():
    temp = random.gauss(25, 5)
    temp = max(0.0, min(110.0, temp))

    hum = random.gauss(50, 15)
    hum = int(round(max(0, min(100, hum))))

    dir_viento = random.choice(DIRECCIONES_VIENTO)

    lectura = {
        "temperatura": round(temp, 2),
        "humedad": hum,
        "direccion_viento": dir_viento,
    }

    return lectura


# main de prueba
if __name__ == "__main__":
    for _ in range(5):
        print(generar_lectura())
