import random
import time

from kafka import KafkaProducer
from sensores import generar_lectura
from codec_payload import encode_lectura_compacta

# carne
TOPIC = "22266"
BOOTSTRAP_SERVER = "iot.redesuvg.cloud:9092"


# main
def main():
    # Producer que envía datos compactados en 3 bytes
    producer = KafkaProducer(
        bootstrap_servers=[BOOTSTRAP_SERVER],
        key_serializer=lambda k: k.encode("utf-8"),
    )

    try:
        while True:
            lectura = generar_lectura()
            print("Lectura original:", lectura)

            payload = encode_lectura_compacta(
                lectura["temperatura"],
                lectura["humedad"],
                lectura["direccion_viento"],
            )

            print("Payload (3 bytes):", payload)

            producer.send(
                TOPIC,
                key="sensor1",
                value=payload,
            )
            producer.flush()

            espera = random.randint(15, 30)
            print(f"Esperando {espera} segundos...\n")
            time.sleep(espera)

    except KeyboardInterrupt:
        print("Producer compacto detenido.")
    finally:
        producer.close()


if __name__ == "__main__":
    main()
