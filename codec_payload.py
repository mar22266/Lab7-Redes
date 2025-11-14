from sensores import DIRECCIONES_VIENTO

# variables
TEMP_BITS = 14
HUM_BITS = 7
WIND_BITS = 3


# recibe datos y devuelve 3 bytes
def encode_lectura_compacta(temperatura, humedad, direccion_viento):
    # Asegurar rangos
    temperatura = max(0.0, min(110.0, temperatura))
    humedad = int(max(0, min(100, humedad)))

    temp_int = int(round(temperatura * 100))

    # Indice de la dirección
    wind_idx = DIRECCIONES_VIENTO.index(direccion_viento)

    packed = (temp_int << (HUM_BITS + WIND_BITS)) | (humedad << WIND_BITS) | wind_idx

    # Convertir a 3 bytes
    payload = packed.to_bytes(3, byteorder="big")

    return payload


# recibe 3 bytes y devuelve dict con los datos
def decode_lectura_compacta(payload):
    if len(payload) != 3:
        raise ValueError("El payload debe tener exactamente 3 bytes.")

    packed = int.from_bytes(payload, byteorder="big")

    # Extraer los 3 bits menos significativos (dirección viento)
    wind_mask = (1 << WIND_BITS) - 1
    wind_idx = packed & wind_mask

    # Desplazar para sacar humedad
    packed >>= WIND_BITS
    hum_mask = (1 << HUM_BITS) - 1
    humedad = packed & hum_mask

    packed >>= HUM_BITS
    temp_int = packed
    temperatura = temp_int / 100.0

    direccion_viento = DIRECCIONES_VIENTO[wind_idx]

    return {
        "temperatura": temperatura,
        "humedad": humedad,
        "direccion_viento": direccion_viento,
    }


if __name__ == "__main__":
    lectura_original = {
        "temperatura": 25.37,
        "humedad": 73,
        "direccion_viento": "SO",
    }

    payload = encode_lectura_compacta(
        lectura_original["temperatura"],
        lectura_original["humedad"],
        lectura_original["direccion_viento"],
    )

    print("Payload bytes:", payload)

    lectura_decodificada = decode_lectura_compacta(payload)
    print("Lectura decodificada:", lectura_decodificada)
