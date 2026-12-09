# Prueba técnica de ingeniero de automatización QA Jr.


## 1. Pruebas de aplicación móvil

### Framework de automatización
El framework elegido para la automatización móvil fue Appium con Python, debido
principalmente a su similitud con el ecosistema de automatización de 
Selenium, el cual ya había manejado previamente en pruebas automatizadas
de aplicaciones web. En este sentido, pude aplicar conceptos ya asimilados
como la búsqueda y uso de selectores desde la interfaz gráfica, las esperas 
explícitas o la implementación del patrón de diseño Page Object Model (POM). 
De este modo, la transición desde la automatización web hacia la automatización 
de apps nativas Android se sintió más fluida y comprensible.

### Ejecución de pruebas automatizadas
A continuación, se indican los pasos a realizar para ejecutar las pruebas de 
la aplicación móvil desde un equipo con sistema operativo Windows 10/11.

El entorno utilizado para estas pruebas es:

| Herramienta          | Versión                              |
|----------------------|--------------------------------------| 
| Windows              | 10/11 (64 bits)                      |
| fnm                  | 1.39.0                               |
| Node.js              | 26.14.0                              |
| npm                  | 11.21.3                              |
| Appium Server        | 4.0.2                                |
| UiAutomator2 Driver  | 10.4.3                               |
| Python               | 3.13.2                               |
| Java JDK             | 21.0.10                              |
| Appium-Python-Client | 6.7.0                                |
| pytest               | 9.2.0                                |
| Selenium             | 4.54.0                               |
| Android SDK Platform | API 28                               |
| Android Emulator     | Android 9.0 (API 28)                 |
| My Demo App          | 2.3.0                                |

#### 1. Descarga e instalación de programas
- Node.js: Desde https://nodejs.org/en/download, ejecutar en Windows 
PowerShell los comandos mostrados.
- Android Studio: Descargar el archivo .exe en https://developer.android.com/studio.
- Python: Descargar archivo de https://www.python.org/downloads/.
- PyCharm: Descargar archivo de https://www.jetbrains.com/pycharm/download/?section=windows.

#### 2. Configurar Android SDK
- Abrir Android Studio.
- Acceder a Menú → Tools → SDK Manager.
- En la pestaña **SDK Platforms**, instalar Android 9.0 (Pie).
- En la pestaña **SDK Tools**, verificar que estén instalados Android SDK Build-Tools, Android SDK Platform-Tools, Android SDK Command-line Tools (latest)
y Android Emulator. Instalar en caso de que alguno no lo esté.
- En la parte superior, localizar **Android SDK Location** y guardar ruta.
- Acceder a Menú → Tools → Device Manager → + → Create Virtual Device.
- Elegir Medium Phone → Next → Seleccionar API 28 "Pie"; Android 9.0 y Google x86_64 System Image → Finish.
- Esperar que se complete la descarga y presionar el botón "Start" del dispositivo.

#### 3. Configuración de variables de entorno
- Buscar "Editar las variables de entorno del sistema" y abrir ventana.
- En "Variables de usuario", seleccionar "Nueva".
- Crear las siguientes variables (se encuentran en formato Nombre: Valor): 
   - JAVA_HOME: C:\Program Files\Android\Android Studio\jbr
   - ANDROID_HOME: Copiar ruta guardada de Android SDK Location del paso 2.
- Seleccionar la variable "Path" en "Variables de usuario" y presionar "Editar".
- Agregar las siguientes entradas al presionar "Nuevo" y "Aceptar", por separado:
   - %JAVA_HOME%\bin
   - %ANDROID_HOME%\platform-tools
   - %ANDROID_HOME%\emulator
   - %ANDROID_HOME%\cmdline-tools\latest\bin
- Presionar "Aceptar"

#### 4. Instalar Appium y UiAutomator2
- Abrir PowerShell.
- Ejecutar `npm.cmd install -g appium@4.0.2`.
- Ejecutar `appium.cmd driver install uiautomator2@10.4.3`.

#### 5. Descargar e instalar la app bajo prueba
- Acceder al repositorio https://github.com/saucelabs/my-demo-app-android.
- Hacer click en Tags → Releases.
- Descargar el archivo mda-2.3.0-27.apk.
- Arrastrar el APK hacia la ventana del emulador y esperar que termine la instalación.

#### 6. Descargar el proyecto desde GitHub
- Acceder al repositorio del proyecto: https://github.com/juandavidaf/mi-proyecto-qa.
- Presionar "Code" → "Download ZIP".
- Descomprimir el archivo.

#### 7. Iniciar el entorno de ejecución
- Abrir una ventana nueva de PowerShell y ejecutar `fnm env --use-on-cd --shell powershell | Out-String | Invoke-Expression` seguido de `appium.cmd`.
- En otra ventana de PowerShell, ejecutar `adb devices` y comprobar que el dispositivo aparece con estado `device`.
- Abrir PyCharm
- Acceder a Menú → File → Open y seleccionar la carpeta mi-proyecto-qa-main. Verificar que dentro de esta carpeta no haya otra carpeta con el mismo nombre. Si la hay, abrir la carpeta hija.
- Abrir la Terminal de Pycharm (Alt + F12) y ejecutar `python -m venv .venv`. Una vez ejecutado, cerrar la terminal.
- Acceder a Menú → File → Settings → Python → Interpreter → Add Interpreter → Add Local Interpreter → Select Existing.
- En Python Path, buscar y seleccionar el archivo \mi-proyecto-qa-main\.venv\Scripts\python.exe y hacer click en "Ok".
- Ejecutar en la terminal de PyCharm `python -c "import sys; print(sys.executable)"`. El resultado debe terminar en `mi-proyecto-qa-main\.venv\Scripts\python.exe`, de no ser así, cerrar la terminal y repetir las dos instrucciones anteriores.
- Ejecutar`.\.venv\Scripts\python.exe -m pip install -r mobile_tests/requirements.txt`.

#### 8. Ejecutar la suite automatizada
- Ejecutar en la terminal de Pycharm `python -m pytest mobile_tests/specs/ -v --html=reports/mobile-report.html --self-contained-html`.
- Esperar a que finalicen las pruebas y revisar el resumen de resultados en la terminal.
- Abrir la carpeta reports/ en el proyecto y localizar el archivo mobile-report.html.
- Abrir el archivo HTML en el navegador para consultar el reporte detallado de ejecución.

#### 9. Ejecuciones posteriores
- Una vez completada la instalación inicial, no es necesario repetir la configuración de Java, Android SDK, Appium, UiAutomator2 ni las dependencias de Python.
- Para ejecutar nuevamente las pruebas, deben repetirse únicamente las cuatro primeras instrucciones del paso 7 y el paso 8.


## 2. Pruebas de API

### Framework de automatización

Se seleccionó Requests + Python como herramientas para la automatización de
pruebas API al ya estar familiarizado con ellas, puesto que las había implementado en un
proyecto previo, por lo que conocía una estructura de trabajo adecuada separando la configuración,
los datos de prueba, las funciones de solicitud HTTP y las funciones de prueba.
Además, esta selección ofrece una solución ligera, ya que Requests permite gestionar de manera 
directa las solicitudes HTTP, facilitando la interacción con los endpoints y el manejo de 
las respuestas del servicio. Por su parte, Pytest proporciona una estructura organizada para
implementar y ejecutar los casos de prueba, realizar aserciones y obtener resultados 
claros sobre el comportamiento de la API. 

### Ejecución de pruebas automatizadas

En esta sección se describen los pasos para ejecutar las pruebas de 
API desde un equipo con sistema operativo Windows 10/11.

El entorno utilizado para estas pruebas es:

| Herramienta | Versión         |
|-------------|-----------------| 
| Windows     | 10/11 (64 bits) |
| Python      | 3.13.2          |
| Requests    | 2.34.2          |
| pytest      | 9.2.0           |
| JSON Schema | 4.26.0          |

#### 1. Descarga e instalación de programas
- Python: Descargar archivo de https://www.python.org/downloads/.
- PyCharm: Descargar archivo de https://www.jetbrains.com/pycharm/download/?section=windows.

#### 2. Descargar el proyecto desde GitHub
- Acceder al repositorio del proyecto: https://github.com/juandavidaf/mi-proyecto-qa.
- Presionar "Code" → "Download ZIP".
- Descomprimir el archivo.

#### 3. Iniciar el entorno de ejecución
- Abrir PyCharm
- Acceder a Menú → File → Open y seleccionar la carpeta mi-proyecto-qa-main. Verificar que dentro de esta carpeta no haya otra carpeta con el mismo nombre. Si la hay, abrir la carpeta hija.
- Abrir la Terminal de Pycharm (Alt + F12) y ejecutar `python -m venv .venv`. Una vez ejecutado, cerrar la terminal.
- Acceder a Menú → File → Settings → Python → Interpreter → Add Interpreter → Add Local Interpreter → Select Existing.
- En Python Path, buscar y seleccionar el archivo \mi-proyecto-qa-main\.venv\Scripts\python.exe y hacer click en "Ok".
- Ejecutar en la terminal de PyCharm `python -c "import sys; print(sys.executable)"`. El resultado debe terminar en `mi-proyecto-qa-main\.venv\Scripts\python.exe`, de no ser así, cerrar la terminal y repetir las dos instrucciones anteriores.
- Ejecutar`.\.venv\Scripts\python.exe -m pip install -r api_tests/requirements.txt`.

#### 4. Ejecutar la suite automatizada
- Ejecutar en la terminal de Pycharm `python -m pytest api_tests/specs/ -v --html=reports/api-report.html --self-contained-html`.
- Esperar a que finalicen las pruebas y revisar el resumen de resultados en la terminal.
- Abrir la carpeta reports/ en el proyecto y localizar el archivo api-report.html.
- Abrir el archivo HTML en el navegador para consultar el reporte detallado de ejecución.

#### 5. Ejecuciones posteriores
- Para ejecutar nuevamente las pruebas, deben repetirse únicamente las dos primeras instrucciones del paso 3 y el paso 4.


### Integración continua
Se implementó un workflow de GitHub Actions para ejecutar automáticamente las pruebas de 
API cada vez que se realiza un push. El workflow realiza las siguientes actividades:

- Configuración del entorno de ejecución con Python 3.13.
- Instalación de dependencias desde api_tests/requirements.txt.
- Ejecución de los casos automatizados mediante pytest.
- Generación de un reporte HTML usando pytest-html y publicación como artefacto descargable.

Lo anterior permite verificar continuamente el estado de las pruebas de API y detectar 
posibles errores de regresión después de incorporar cambios al proyecto. Por su parte,
los reportes permiten consultar información detallada de cada ejecución, incluyendo 
pruebas aprobadas, fallidas y sus respectivos resultados.


## 3. Prueba de eventos con Apache Kafka

### Descripción
Se implementó adicionalmente una prueba de integración para validar la publicación y 
recepción de eventos de telemetría mediante Apache Kafka. Se utiliza un productor para 
enviar mensajes JSON a un tópico y un consumidor para recuperar los eventos, verificando 
su integridad y estructura.

### Ejecución de prueba automatizada
Para ejecutar la prueba de eventos en un equipo con sistema operativo Windows 10/11
se deben seguir los pasos listados a continuación.

El entorno utilizado para esta prueba es:

| Herramienta   | Versión         |
|---------------|-----------------| 
| Windows       | 10/11 (64 bits) |
| Python        | 3.13.2          |
| pytest        | 9.2.0           |
| kafka-python  | 3.0.13          |
| Apache Kafka  | 4.1.1           |
| Docker Engine | 5.8.1           |
| WSL2          | 2               |

#### 1. Descarga e instalación de programas
- Python: Descargar archivo de https://www.python.org/downloads/.
- PyCharm: Descargar archivo de https://www.jetbrains.com/pycharm/download/?section=windows.

#### 2. Instalar WSL2 y Ubuntu
- Abrir PowerShell como administrador.
- Ejecutar `wsl --install -d Ubuntu`.
- Completar la configuración creando un usuario y contraseña.

#### 3. Instalar y configurar Docker Desktop
- Descargar Docker Desktop desde https://docs.docker.com/desktop/setup/install/windows-install/.
- Abrir la aplicación y dirigirse a Settings → WSL Integration.
- Activar la opción "Enable integration with my default WSL distro" y en "Enable integration with additional distros" seleccionar "Ubuntu".

#### 4. Descargar el proyecto desde GitHub
- Acceder al repositorio del proyecto: https://github.com/juandavidaf/mi-proyecto-qa.
- Presionar "Code" → "Download ZIP".
- Descomprimir el archivo.

#### 5. Iniciar el servicio de Kafka
- En PowerShell, dirigirse a la carpeta del proyecto.
- Ejecutar `docker compose up -d`.
- Ejecutar `docker ps` y comprobar que `Status` sea `Up`.

#### 6. Iniciar el entorno de ejecución
- Abrir PyCharm
- Acceder a Menú → File → Open y seleccionar la carpeta mi-proyecto-qa-main. Verificar que dentro de esta carpeta no haya otra carpeta con el mismo nombre. Si la hay, abrir la carpeta hija.
- Abrir la Terminal de Pycharm (Alt + F12) y ejecutar `python -m venv .venv`. Una vez ejecutado, cerrar la terminal.
- Acceder a Menú → File → Settings → Python → Interpreter → Add Interpreter → Add Local Interpreter → Select Existing.
- En Python Path, buscar y seleccionar el archivo \mi-proyecto-qa-main\.venv\Scripts\python.exe y hacer click en "Ok".
- Ejecutar en la terminal de PyCharm `python -c "import sys; print(sys.executable)"`. El resultado debe terminar en `mi-proyecto-qa-main\.venv\Scripts\python.exe`, de no ser así, cerrar la terminal y repetir las dos instrucciones anteriores.
- Ejecutar`.\.venv\Scripts\python.exe -m pip install -r event_tests/requirements.txt`.

#### 7. Crear tópico
- En PowerShell, dirigirse a la carpeta del proyecto.
- Ejecutar `docker exec kafka /opt/kafka/bin/kafka-topics.sh --create --topic gps-raw-events --bootstrap-server localhost:9092 --partitions 1 --replication-factor 1`.

#### 8. Ejecutar prueba automatizada
- Ejecutar en la terminal de Pycharm `python -m pytest event_tests/specs/ -v --html=reports/events-report.html --self-contained-html`.
- Esperar a que finalicen la prueba y revisar el resumen de resultados en la terminal.
- Ejecutar en PowerShell `docker compose down`.
- Abrir la carpeta reports/ en el proyecto y localizar el archivo events-report.html.
- Abrir el archivo HTML en el navegador para consultar el reporte detallado de ejecución.

#### 9. Ejecuciones posteriores
- Para ejecutar nuevamente la prueba, deben repetirse únicamente los pasos 5, 6 y 8.