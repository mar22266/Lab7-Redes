from kafka import KafkaConsumer
import matplotlib.pyplot as plt

from codec_payload import decode_lectura_compacta

# carne
TOPIC = "22266"
BOOTSTRAP_SERVER = "iot.redesuvg.cloud:9092"


# main
def main():
    print("Creando consumer compacto...")
    print(f"Conectando a {BOOTSTRAP_SERVER}, topic='{TOPIC}'")

    # crear consumer
    consumer = KafkaConsumer(
        TOPIC,
        bootstrap_servers=[BOOTSTRAP_SERVER],
        auto_offset_reset="latest",
        enable_auto_commit=True,
        group_id=None,
    )

    print("Suscripción actual:", consumer.subscription())
    print("Esperando mensajes compactos... (Ctrl+C para salir)")

    temperaturas = []
    humedades = []
    indices = []

    plt.ion()
    fig, (ax_temp, ax_hum) = plt.subplots(2, 1, figsize=(8, 6))

    i = 0

    try:
        for mensaje in consumer:
            payload = mensaje.value

            print(">>> LLEGÓ MENSAJE RAW:", payload)

            # Si no es un payload de 3 bytes se ignora
            if len(payload) != 3:
                print("   Saltando mensaje NO compacto, len =", len(payload))
                continue

            lectura = decode_lectura_compacta(payload)

            i += 1
            temperaturas.append(lectura["temperatura"])
            humedades.append(lectura["humedad"])
            indices.append(i)

            print(f"Mensaje #{i}: payload={payload}, lectura={lectura}")

            ax_temp.clear()
            ax_hum.clear()

            ax_temp.plot(indices, temperaturas, marker="o")
            ax_temp.set_title("Temperatura (compacta)")
            ax_temp.set_ylabel("°C")

            ax_hum.plot(indices, humedades, marker="o")
            ax_hum.set_title("Humedad (compacta)")
            ax_hum.set_ylabel("%")
            ax_hum.set_xlabel("Muestras")

            fig.tight_layout()
            plt.pause(0.1)

    except KeyboardInterrupt:
        print("Consumer compacto detenido.")
    finally:
        plt.ioff()
        plt.show()


if __name__ == "__main__":
    main()
