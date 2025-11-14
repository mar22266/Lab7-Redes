import json

from kafka import KafkaConsumer
import matplotlib.pyplot as plt

# carne
TOPIC = "22266"
BOOTSTRAP_SERVER = "iot.redesuvg.cloud:9092"


# main
def main():
    # Consumer que recibe JSON y lo decodifica
    consumer = KafkaConsumer(
        TOPIC,
        bootstrap_servers=[BOOTSTRAP_SERVER],
        auto_offset_reset="earliest",
        enable_auto_commit=True,
        group_id="grupo_labo7",
        value_deserializer=lambda v: json.loads(v.decode("utf-8")),
    )

    temperaturas = []
    humedades = []
    indices = []

    plt.ion()
    fig, (ax_temp, ax_hum) = plt.subplots(2, 1, figsize=(8, 6))

    i = 0
    print("Esperando mensajes... (Ctrl+C para salir)")

    try:
        for mensaje in consumer:
            data = mensaje.value
            i += 1

            temp = data["temperatura"]
            hum = data["humedad"]
            dir_viento = data["direccion_viento"]

            temperaturas.append(temp)
            humedades.append(hum)
            indices.append(i)

            print(f"Recibido #{i}: {data}")

            ax_temp.clear()
            ax_hum.clear()

            ax_temp.plot(indices, temperaturas, marker="o")
            ax_temp.set_title("Temperatura")
            ax_temp.set_ylabel("°C")

            ax_hum.plot(indices, humedades, marker="o")
            ax_hum.set_title("Humedad")
            ax_hum.set_ylabel("%")
            ax_hum.set_xlabel("Muestras")

            fig.tight_layout()
            plt.pause(0.1)

    except KeyboardInterrupt:
        print("Consumer detenido por el usuario.")
    finally:
        plt.ioff()
        plt.show()


if __name__ == "__main__":
    main()
