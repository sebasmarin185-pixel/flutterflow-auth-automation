# Automatización de Inicio de Sesión en Aplicaciones Flutter Web

Este proyecto contiene un script de automatización desarrollado en Python con Selenium WebDriver para gestionar el inicio de sesión en plataformas construidas sobre FlutterFlow (Flutter Web). 

El desarrollo resuelve la limitación de entrada de datos en componentes reactivos mediante la inyección directa de JavaScript, forzando la actualización del estado interno de la interfaz web.

## Características Técnicas

* **Manipulación del DOM:** Inyección de código JavaScript con `execute_script` y disparo de eventos nativos (`dispatchEvent`) para asegurar que el formulario capture las credenciales introducidas.
* **Control de navegación:** Sincronización lógica de tiempos de espera para la carga correcta de la interfaz Single Page Application (SPA).
* **Gestión segura de datos:** Integración del módulo `os` para cargar el correo y la contraseña desde variables de entorno, evitando la exposición de accesos en el código.
* **Verificación visual:** Captura de pantalla automatizada al finalizar el proceso para registrar el estado de la sesión.

## Tecnologías utilizadas

* Python 3.x
* Selenium WebDriver (Firefox)
* JavaScript nativo para manipulación de nodos

## Configuración y Ejecución

1. Clonar el repositorio:
   ```bash
   git clone https://github.com
   cd flutterflow-auth-automation
   ```

2. Instalar dependencias:
   ```bash
   pip install selenium
   ```

3. Definir las variables de entorno con tus accesos antes de arrancar:
   ```bash
   export COTIZACION_USER="tu_correo@empresa.com"
   export COTIZACION_PASSWORD="tu_contraseña_segura"
   ```

4. Ejecutar el script principal:
   ```bash
   python main.py
   ```

Desarrollado por Sebastián Marín Galindo.
