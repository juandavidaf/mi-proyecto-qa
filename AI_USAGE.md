# Bitácora de uso de IA

## Pruebas móviles

- Herramientas utilizadas: Se usó ChatGPT para crear el fixture de driver
Appium, importar los módulos necesarios para la ejecución de las pruebas y
resolver problemas concretos relacionados con la interacción con la app móvil,
por ejemplo, realizar un scroll down para encontrar un elemento en particular.
- Ejemplos de prompts:
  - "Cómo puedo crear ese fixture de pytest que inicialice el driver de 
  Appium y funcione similar a los métodos setup y teardown? Puedes explicarme 
  línea por línea la función de cada instrucción?"
  - "Quisiera una función que simplemente haga un scroll down hasta abajo 
  totalmente. Pensaba hacer scroll hasta encontrar este elemento: 
  `android.widget.TextView text="carry.allTheThings() with the sleek, 
  streamlined Sly Pack that melds uncompromising style with unequaled 
  laptop and tablet protection." resource-id="com.saucelabs.mydemoapp.android:id/descTV">` 
  Puedo usar como strategy una ID?" 
- Corrección de errores: La IA recomendaba usar AppiumBy.ANDROID_UIAUTOMATOR 
junto con UiScrollable para localizar una opción del menú que no siempre estaba 
visible en pantalla. Se identificó que la estrategia anterior estaba obsoleta y 
se buscó una alternativa utilizando los comandos móviles de Appium mediante execute_script().
Sin embargo, en la primera solución propuesta se usaba una estrategia -android predicate string, 
pero Appium no podía encontrar el elemento de esta forma. Por tanto,
decidí revisar el localizador y cambiar la estrategia a accessibility id, permitiendo
así que Appium encontrara el elemento.

## Pruebas de API

- Herramientas utilizadas: Se usó ChatGPT para construir desde cero el JSON Schema
usado para la validación de contrato y para saber cómo generar un dato dinámico único
usando el módulo uuid.
- Ejemplos de prompts:
  - "Puedes indicarme las reglas generales de cómo se debe estructurar el 
  JSON Schema en Postman, es decir, qué información debe colocarse y cuál 
  puede omitirse?"
  - "Cómo genero entonces un comentario dinámico usando uuid, para que cambie en cada ejecución?"
- Corrección de errores: No se presentaron errores evidenciables en las soluciones sugeridas
por la IA para las pruebas de API.

## Pruebas de eventos

- Herramientas utilizadas: Se usó ChatGPT para construir los scripts consumer.py, producer.py y
test_gps_events.py desde cero y para entender la lógica detrás de Apache Kafka, al ser una 
herramienta que no había usado previamente.
- Ejemplos de prompts:
  - "Quiero implementar ese consumidor de Kafka en Python utilizando kafka-python. Ayúdame a 
  construir el código paso a paso, explicando qué hace cada configuración y cada instrucción"
  - "Puedes explicarme desde el inicio qué es Kafka, qué función cumple un broker, qué son los 
  tópicos, cómo se relacionan el productor y el consumidor y qué sucede con los mensajes cuando 
  se publican y posteriormente se consumen?"
- Corrección de errores: No se presentaron errores evidenciables en las soluciones sugeridas
por la IA para las pruebas de eventos.