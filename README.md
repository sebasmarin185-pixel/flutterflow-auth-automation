# FlutterFlow Web Authentication & Session Automation Pipeline

Este proyecto es una solución técnica avanzada de **automatización de pruebas y control de sesiones** diseñada en **Python** con **Selenium WebDriver**. Está específicamente optimizada para interactuar de forma desasistida con Single Page Applications (SPA) construidas sobre el framework **FlutterFlow (Flutter Web)**, resolviendo las limitaciones tradicionales de entrada de datos en componentes reactivos de UI mediante inyección directa de JavaScript.

---

## 🚀 Características y Retos Técnicos Resueltos

* **Manipulación Avanzada del DOM (State Override):** Las aplicaciones de Flutter Web no suelen responder al comando estándar `.send_keys()` de Selenium debido a la forma en que gestionan su estado interno. Este script implementa ejecuciones personalizadas en JavaScript (`execute_script`) e inyecta eventos de entrada nativos (`dispatchEvent(new Event('input'))`) para obligar a la interfaz a capturar las credenciales.
* **Orquestación Limpia de Navegación:** Parametrización y control de tiempos de espera lógicos para mitigar problemas de sincronización durante la renderización y carga asíncrona de recursos en la SPA.
* **Seguridad de Grado Corporativo:** Implementación del módulo estándar `os` de Python para la ingesta de credenciales altamente confidenciales mediante **variables de entorno (`os.getenv`)**, garantizando que ninguna contraseña ni correo corporativo real quede expuesto en el código fuente del repositorio.
* **Auditoría y Evidencia Técnica:** Flujo integrado para la captura de pantalla automatizada (`save_screenshot`) como método de verificación visual del éxito de la autenticación o del estado final del pipeline.

---

## 🛠️ Tecnologías y Herramientas

* **Lenguaje Principal:** Python 3.x
* **Framework de Automatización:** Selenium WebDriver (GeckoDriver / Firefox)
* **Entorno Web Objetivo:** FlutterFlow / Flutter Web Architecture
* **Seguridad:** Gestión de Variables de Entorno del Sistema (`os`)

---

## 📋 Arquitectura del Proceso

1. **Inicialización Limpia:** Se configura una instancia temporal de Firefox deshabilitando extensiones, sandbox y uso de memoria compartida para maximizar la velocidad.
2. **Carga de Credenciales Seguras:** El script valida la existencia de las variables de entorno para la inyección de los datos de acceso.
3. **Navegación Dinámica:** Acceso directo al endpoint de login (`/login`).
4. **Inyección JS e Interceptación de Eventos:** Se localizan los nodos del DOM de tipo `email` y `password`, se sobrescriben sus valores y se despachan los eventos necesarios para actualizar el estado del formulario en Flutter.
5. **Autenticación (Submit):** Simulación del clic en el botón de envío y procesamiento de la redirección.
6. **Auditoría Visual:** Generación automática de una captura de pantalla guardada localmente como reporte técnico de la sesión.

---

## 🔧 Configuración y Uso Local

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com
   cd flutterflow-auth-automation
   ```

2. **Instalar dependencias:**
   ```bash
   pip install selenium
   ```

3. **Inyectar las Variables de Entorno de Seguridad:**
   Antes de arrancar el script, configura tus credenciales en la terminal para que Python pueda leerlas sin exponerlas en el código:
   ```bash
   export COTIZACION_USER="tu_correo@empresa.com"
   export COTIZACION_PASSWORD="tu_contraseña_segura"
   ```

4. **Ejecutar la automatización:**
   ```bash
   python main.py
   ```

---

## 📈 Impacto de Negocio Demostrable
* **Eficiencia Operativa:** Automatiza el acceso y la extracción/monitoreo inicial en portales corporativos que carecen de una API REST pública.
* **Seguridad y Cumplimiento:** Establece una arquitectura estándar para el manejo de credenciales dentro del equipo de datos, eliminando el riesgo de fugas de información (*data leaks*).

---
**Desarrollado por:** Sebastián Marín Galindo - Analista de Datos / BI
# flutterflow-auth-automation
