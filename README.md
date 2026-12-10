# Automatización de Descarga de Reportes Web (Web Scraping / RPA)

## 📝 Descripción del Proyecto
Este script en Python automatiza la extracción y descarga de reportes gerenciales desde un portal web interno. Antes, este proceso se realizaba manualmente mes por mes, consumiendo horas de trabajo. Ahora, el bot navega, selecciona los rangos de fechas y descarga los archivos de Excel de forma autónoma.

## 🛠️ Tecnologías Utilizadas
* **Python 3**
* **Selenium WebDriver:** Para la navegación e interacción con la página web.
* **Pandas & Dateutil:** Para el cálculo de fechas y manejo de rangos.
* **ActionChains:** Para la gestión de ventanas emergentes y descargas.

## ⚙️ Lógica del Script
1. Inicia el navegador Edge con un perfil de usuario específico para mantener la sesión activa (Cookies).
2. Calcula el rango de fechas a descargar (desde el 01 de enero hasta el día anterior al actual).
3. Itera mes por mes, ingresando las fechas en la plataforma web.
4. Hace clic en "Buscar", espera la carga y acciona el botón de "Exportar a Excel".
5. Presiona "Enter" para confirmar la descarga automática y pasa al siguiente mes.

*(Nota: Por motivos de confidencialidad, las URLs, rutas de carpetas locales y nombres exactos de los reportes han sido modificados en este código de muestra).*

## 📂 Cómo ejecutarlo
1. Clona el repositorio.
2. Instala las dependencias: `pip install selenium pandas python-dateutil`
3. Ejecuta el archivo principal: `python Descarga de reporte.py`
