import json
import random
import time

from kafka import KafkaProducer
from sensores import generar_lectura

# carne
TOPIC = "22266"
BOOTSTRAP_SERVER = "iot.redesuvg.cloud:9092"


def main():
    # Producer que envía JSON
    producer = KafkaProducer(
        bootstrap_servers=[BOOTSTRAP_SERVER],
        value_serializer=lambda v: json.dumps(v).encode("utf-8"),
        key_serializer=lambda k: k.encode("utf-8"),
    )

    try:
        while True:
            lectura = generar_lectura()
            print("Enviando:", lectura)

            producer.send(TOPIC, key="sensor1", value=lectura)
            producer.flush()

            # Esperar 15–30 segundos
            espera = random.randint(15, 30)
            print(f"Esperando {espera} segundos...\n")
            time.sleep(espera)

    except KeyboardInterrupt:
        print("Producer detenido por el usuario.")
    finally:
        producer.close()


if __name__ == "__main__":
    main()
