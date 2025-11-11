# Respuesta: Modificación para Comunicarse con Otro Servicio (Base de Datos Externa)

Para integrar el microservicio de factorial con otro servicio que gestiona el historial de cálculos, se deben introducir dos modificaciones fundamentales desde el punto de vista arquitectónico:

Primero, se incorpora una capa de integración: tras realizar el cálculo del factorial y determinar si es par o impar, el microservicio debe comunicarse con el servicio externo mediante una solicitud HTTP POST. Esta llamada debe incluir los datos relevantes (número recibido, factorial resultante y etiqueta de paridad) y estar acompañada de un manejo robusto de errores—como reintentos o tolerancia a fallos—para garantizar la resiliencia del sistema sin comprometer la respuesta al cliente.

Segundo, se refuerza la separación de responsabilidades: el microservicio de factorial se limita exclusivamente a su lógica de negocio (calcular y clasificar), mientras que la persistencia del historial se delega completamente al otro servicio. Este enfoque promueve un diseño limpio, modular y escalable, alineado con los principios de arquitectura de microservicios, donde cada componente tiene una única responsabilidad bien definida.







