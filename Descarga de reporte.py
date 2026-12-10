from selenium import webdriver
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from datetime import datetime, timedelta
import pandas as pd
from dateutil.relativedelta import relativedelta as relativo
import time
#===========================================================================================================================
def click_Buscar(navegador):
    boton_buscar = WebDriverWait(navegador, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//span[text()='Buscar']/parent::button"))
        )
    boton_buscar.click()
#===========================================================================================================================
def click_Fecha_Inicio (navegador, nueva_fecha):
    campo_fecha = WebDriverWait(navegador, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "input.p-datepicker-input")))
    
    campo_fecha.click()

    # Borrar el texto anterior
    campo_fecha.send_keys(Keys.CONTROL + "a")
    campo_fecha.send_keys(Keys.BACKSPACE)

    # Escribir la nueva fecha y presionar Enter
    campo_fecha.send_keys(nueva_fecha)
    campo_fecha.send_keys(Keys.ENTER)
#===========================================================================================================================
def click_Fecha_Hasta(navegador, indice_campo, nueva_fecha):
    WebDriverWait(navegador, 10).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, "input.p-datepicker-input"))
    )
    
    # 2. Los guardamos en una lista y elegimos el que nos pidan
    campos = navegador.find_elements(By.CSS_SELECTOR, "input.p-datepicker-input")
    campo_fecha = campos[indice_campo]
    
    # 3. Hacemos clic y borramos
    campo_fecha.click()
    campo_fecha.send_keys(Keys.CONTROL + "a")
    campo_fecha.send_keys(Keys.BACKSPACE)
    
    # 4. Escribimos la nueva fecha y presionamos Enter
    campo_fecha.send_keys(nueva_fecha)
    campo_fecha.send_keys(Keys.ENTER)
#===========================================================================================================================
def click_Exportar(navegador):
    boton_excel = WebDriverWait(navegador, 15).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "button:has(span.pi-file-excel)")))
    boton_excel.click()
#===========================================================================================================================
def SUMA_MES (FechaInicial, FechaFinal):
    while FechaInicial < hoy_InicioMes:
        Desde_Texto = (f"{FechaInicial.day:02d}/{FechaInicial.month:02d}/{FechaInicial.year}")
        Hasta_Texto = (f"{FechaFinal.day:02d}/{FechaFinal.month:02d}/{FechaFinal.year}")

        print(f"Descargando: {Desde_Texto} al {Hasta_Texto}")
        click_Fecha_Inicio(Navegador,Desde_Texto)
        click_Fecha_Hasta(Navegador,1,Hasta_Texto)
        click_Buscar(Navegador)

        time.sleep(10)

        click_Exportar(Navegador)

        time.sleep(5)

        ActionChains(Navegador).send_keys(Keys.ENTER).perform()

        time.sleep(20)


        FechaInicial = FechaInicial + relativo(months=1)
        FechaFinal= FechaFinal + pd.offsets.MonthEnd(1)

    menos_1 = (hoy- timedelta(days=1))
    Desde_Texto_Hoy = (f"{hoy_InicioMes.day:02d}/{hoy_InicioMes.month:02d}/{hoy_InicioMes.year}")
    Hasta_Texto_Hoy = (f"{menos_1.day:02d}/{menos_1.month:02d}/{menos_1.year}")

    print(f"Descargando: {Desde_Texto_Hoy} al {Hasta_Texto_Hoy}\n")
    
    click_Fecha_Inicio(Navegador,Desde_Texto_Hoy)
    click_Fecha_Hasta(Navegador,1,Hasta_Texto_Hoy)
    click_Buscar(Navegador)

    time.sleep(10)

    click_Exportar(Navegador)

    time.sleep(5)

    ActionChains(Navegador).send_keys(Keys.ENTER).perform()
    input("Presiona Enter para salir: ")
#===========================================================================================================================

print("=====================")
print("ABRIENDO NAVEGADOR...")
print("=====================")
# iniciar el navegador Edge
edge_options = Options()
edge_options.add_experimental_option("detach", True)

edge_options.add_argument(r"--user-data-dir=C:\Ruta\a\tu\carpeta\de\cookies")
edge_options.add_argument("--disable-blink-features=AutomationControlled")
edge_options.add_experimental_option("excludeSwitches", ["enable-automation"])

Navegador = webdriver.Edge(options=edge_options)
Navegador.get("")

print("====================")
print("LOCALIZANDO BOTON...")
print("====================")

#esperar a que cargue el boton de horas-------------------------------------------------------------------------------
botonHoras= WebDriverWait(Navegador, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//span[text()='Centro de Reportes']/parent::li")))
botonHoras.click()

# boton de reporte de horas-------------------------------------------------------------------------------------------
boton_reporte = WebDriverWait(Navegador, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//p[text()='Reporte completo']")))
boton_reporte.click()

# flujo de fechas -----------------------------------------------------------------------------------------------------
hoy = datetime.now()
hoy_InicioMes= datetime(hoy.year,hoy.month,1)
Enero = datetime(hoy.year,1,1)

duda = input("¿Quieres descargar el reporte? Y/N: ")
print("================================================")
if duda == "Y":
    SUMA_MES(Enero,Enero+pd.offsets.MonthEnd(0))
else:  print("saliendo del programa....")