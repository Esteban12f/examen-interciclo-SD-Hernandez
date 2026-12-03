## Recorrido de la solicitud
Se envia una solicitud HTTP al servicio entrada por el puerto 5000 para después enviar los datos que recibio (cantidad y precio unitario) a Procesador por medio de un HTTP POST y dicho servicio realiza la multiplicacion. 

El resultado lo recibe entrada y devuelve la respuesta al cliente.

## Análisis de falla
Entrada al utilizar localhost para hablar con procesador y al tener cada contenedor su propio entorno de red la conexion puede fallar.

Para solucionar este problema se utiliza el nombre del servicio definido en Docker Compose y su puerto interno:
- http://procesador:5001/calcular.


## Requisitos

- Docker Desktop.
- Docker Compose.
- Navegador web.
- Conexión a Internet para las imágenes.

## Ejecución

Comandos:
- docker compose up --build


Para verificar los servicios desde otra terminal:

- docker compose ps


## Pruebas

En el navegador colocar:

- http://localhost:5000/pedido?cantidad=3&precio=4

Resultado esperado:

- {"subtotal":12.0}

Para probar otros valores se pueden modificar cantidad y precio:

- http://localhost:5000/pedido?cantidad=6&precio=7

Resultado esperado:

- {"subtotal":42.0}

### Detener la aplicación

- docker compose down