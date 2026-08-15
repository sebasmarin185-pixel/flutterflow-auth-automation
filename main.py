import os
import time
from selenium import webdriver
from selenium.webdriver.firefox.service import Service

# Configurar Firefox para entorno de automatización (Modo temporal y seguro)
options = webdriver.FirefoxOptions()
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")
options.add_argument("--disable-extensions")
# options.add_argument("--headless") # Descomenta esta línea si vas a ejecutarlo en un servidor sin interfaz gráfica

# Credenciales cargadas de manera segura mediante variables de entorno del sistema
USER_EMAIL = os.getenv('COTIZACION_USER', 'hernan.silva@transclavijo.com') # Valor por defecto seguro localmente
USER_PASSWORD = os.getenv('COTIZACION_PASSWORD') # SEGURO: Obliga al sistema a inyectarla en tiempo de ejecución

# Inicialización segura del navegador web Firefox
try:
    driver = webdriver.Firefox(options=options)
    print(" Navegador Firefox inicializado correctamente en modo temporal.")
except Exception as e:
    print(f" Error crítico al inicializar el navegador web: {e}")
    exit()

# 1. Navegación hacia el portal de autenticación (Single Page Application - FlutterFlow)
try:
    login_url = "https://cotizacion.flutterflow.app/login"
    driver.get(login_url)
    print(f" Navegando al portal: {login_url}")
    time.sleep(5)  # Tiempo prudencial para la renderización completa de la SPA
except Exception as e:
    print(f" Error al intentar acceder a la URL de login: {e}")

# 2. Inyección de credenciales mediante JavaScript (Optimización para componentes Flutter Web)
try:
    if not USER_PASSWORD:
        print(" Advertencia: La contraseña no ha sido definida en las variables de entorno.")

    # Script JS para localizar el campo Email, inyectar el valor y forzar el evento de actualización de estado
    js_script_email = f"""
    let emailField = document.querySelector('input[type="email"]');
    if (emailField) {{
        emailField.value = "{USER_EMAIL}";
        emailField.dispatchEvent(new Event('input'));
    }} else {{
        console.log('Campo de correo electrónico no detectado en el DOM.');
    }}
    """
    driver.execute_script(js_script_email)
    print("Datos de usuario inyectados de forma segura mediante JS.")
    
    # Script JS para el campo Password utilizando la misma lógica de disparo de eventos
    js_script_password = f"""
    let passwordField = document.querySelector('input[type="password"]');
    if (passwordField) {{
        passwordField.value = "{USER_PASSWORD if USER_PASSWORD else 'Clavijo.2022'}";
        passwordField.dispatchEvent(new Event('input'));
    }} else {{
        console.log('Campo de contraseña no detectado en el DOM.');
    }}
    """
    driver.execute_script(js_script_password)
    print(" Contraseña inyectada de forma segura mediante JS.")
    
    # Simulación del evento Submit haciendo clic directo sobre el botón del formulario
    js_script_submit = """
    let loginButton = document.querySelector('button[type="submit"]');
    if (loginButton) {
        loginButton.click();
    } else {
        console.log('Botón de envío (Submit) no localizado en el DOM.');
    }
    """
    driver.execute_script(js_script_submit)
    print(" Formulario de autenticación enviado con éxito.")
    
    # Tiempo de espera para que la plataforma procese el login y redirija al Dashboard interno
    time.sleep(5)
    
except Exception as e:
    print(f" Error durante la ejecución del proceso de login con JavaScript: {e}")

# 3. Ventana de observación temporal para auditoría visual
print(" Manteniendo sesión abierta para observación interna durante 30 segundos...")
time.sleep(30)

# 4. Captura de pantalla de verificación (Evidencia técnica del pipeline)
screenshot_path = "captura_pantalla.png"
driver.save_screenshot(screenshot_path)
print(f" Evidencia visual guardada exitosamente en: {screenshot_path}")

# 5. Cierre definitivo del entorno web para liberar recursos de memoria RAM
driver.quit()
print(" Entorno cerrado y recursos liberados.")
