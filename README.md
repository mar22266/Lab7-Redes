# Laboratorio 7 – IoT: Estación Meteorológica

Implementar y simular una estación meteorológica basada en IoT que envía telemetría a un servidor Apache Kafka, utilizando un productor y un consumidor que:

- Generan lecturas simuladas de temperatura, humedad y dirección del viento.
- Publican los datos periódicamente hacia un **Kafka Broker** como un nodo IoT en el borde (Edge).
- Consumen los mensajes desde Kafka y los **grafican en tiempo real**.
- Adaptan el formato de los mensajes a un **payload máximo de 3 bytes**, codificando y decodificando los datos de forma compacta para trabajar bajo restricciones típicas de redes IoT.

