import selenium
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
#from webdriver_manager.chrome import ChromeDriverManager # pip install webdriver-manager
from selenium.webdriver import ActionChains
from selenium.webdriver.common.keys import Keys
from time import sleep
import os
from dotenv import load_dotenv


load_dotenv("config/.env")

USER = os.getenv("USER")
PASSWORD = os.getenv("PASSWORD")

opts = Options()
opts.add_argument("user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/113.0.0.0 Safari/537.36")
driver = webdriver.Chrome(options=opts)

driver.get('https://sistemamaestro.mineducacion.gov.co/SistemaMaestro/login.xhtml')
user = USER
password = PASSWORD
sleep(2)
# Obtengo los inputs de usuario y password
input_user = WebDriverWait(driver, 4).until(EC.presence_of_element_located((By.XPATH, '//*[@id="formlogin:j_idt64:inputLogin"]')))
input_user.send_keys(user)
sleep(0.5)
input_pass = WebDriverWait(driver, 4).until(EC.presence_of_element_located((By.XPATH, '//*[@id="formlogin:j_idt64:inputPassword"]')))
input_pass.send_keys(password)
sleep(0.5)
# Obtengo el boton de login
login_button = driver.find_element(By.XPATH, '//*[@id="formlogin:j_idt64:butLoggear"]/span[2]')
login_button.click()  # Le doy click
sleep(5)
# se repite el proceso porque así funciona la página
input_user = WebDriverWait(driver, 4).until(EC.presence_of_element_located((By.XPATH, '//*[@id="formlogin:j_idt64:inputLogin"]')))
input_user.send_keys(user)
sleep(0.5)
# Obtengo los inputs de usuario (linea 28) y password
input_pass = WebDriverWait(driver, 4).until(EC.presence_of_element_located((By.XPATH, '//*[@id="formlogin:j_idt64:inputPassword"]')))
input_pass.send_keys(password)
sleep(0.5)
# Obtengo el boton de login
login_button = driver.find_element(By.XPATH, '//*[@id="formlogin:j_idt64:butLoggear"]/span[2]')
login_button.click()  # Le doy click
sleep(3)

path = os.getcwd()
pathArchivoVacantes = path + '/listado_agenda.xlsx'
#pathArchivoVacantes = '/Volumes/GoogleDrive/.shortcut-targets-by-id/1QQpv-gsNTab-8IIfZuH-1nMZIhBfu1gC/Colab Notebooks/Proyecto SISMA gobCauca/listado_agenda.xlsx'
datosVacantes = pd.read_excel(pathArchivoVacantes)
dataVacantes = pd.DataFrame(datosVacantes)
vacantesID = dataVacantes['ID']
areas = dataVacantes['area']

print(vacantesID)
print(areas)

def inputAreaCodigo():
    input_area = WebDriverWait(driver, 4).until(
        EC.presence_of_element_located((By.XPATH, '//*[@id="accordion:resultados:tblVacantesAgrup:j_idt75:filter"]')))
    input_area.send_keys(areaInput)
    sleep(3)

    areaSelect_button = driver.find_element(By.XPATH, '//*[@id="accordion:resultados:tblVacantesAgrup_data"]')
    areaSelect_button.click()
    sleep(12)

    input_codigo = WebDriverWait(driver, 4).until(
        EC.presence_of_element_located((By.XPATH, '//*[@id="accordion:resultados:tblVacantes:j_idt98:filter"]')))
    input_codigo.send_keys(codeInput)
    sleep(2)

    vacante_Button = driver.find_element(By.XPATH, '//*[@id="accordion:resultados:tblVacantes_data"]/tr')
    vacante_Button.click()
    sleep(4)

def Preseleccion():
    preseleccionButton = driver.find_element(By.XPATH,
                                             '//*[@id="accordion:tabViewValores:btnPreseleccionarTodos"]/span')
    preseleccionButton.click()
    sleep(3)

    confirmaPreseleccionButton = WebDriverWait(driver, 4).until(
        EC.presence_of_element_located((By.XPATH, '//*[@id="ElegiblePop2:j_idt407"]/span[2]')))

    confirmaPreseleccionButton = driver.find_element(By.XPATH, '//*[@id="ElegiblePop2:j_idt407"]/span[2]')
    confirmaPreseleccionButton.click()
    sleep(10)

def Agendar():
    agendamiento_Button = WebDriverWait(driver, 4).until(
        EC.presence_of_element_located((By.XPATH, '//*[@id="accordion:tabViewValores"]/ul/li[2]/a')))
    agendamiento_Button = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewValores"]/ul/li[2]/a')
    agendamiento_Button.click()
    sleep(3)

    agendar_Button = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewValores:btnAgendarTodos"]/span')
    agendar_Button.click()
    sleep(3)

    confirma_agendarButton = driver.find_element(By.XPATH, '//*[@id="ElegiblePop2:j_idt407"]/span[2]')
    confirma_agendarButton.click()
    sleep(3)

    ciudad_Button = driver.find_element(By.XPATH, '//*[@id="FormAgenda:idInputCiudad"]/div[3]/span')
    ciudad_Button.click()
    sleep(2)

    ciudad_input = driver.find_element(By.XPATH, '//*[@id="FormAgenda:idInputCiudad_filter"]')
    ciudad_input.send_keys('Popayan')
    sleep(1)

    ciudad_select = driver.find_element(By.XPATH, '//*[@id="FormAgenda:idInputCiudad_28"]/td')
    ciudad_select.click()
    sleep(2)

    lugar_entrevista = driver.find_element(By.XPATH, '//*[@id="FormAgenda:idInputLugar"]')
    lugar_entrevista.send_keys('NO PRESENCIAL, los preseleccionados agendados se contactarán a través de medios virtuales (correo electrónico y/o mensaje de texto) o llamada telefónica.')
    sleep(1)

    comentarios = driver.find_element(By.XPATH, '//*[@id="FormAgenda:idInputCom"]')
    comentarios.send_keys('La Secretaría de Educación del Cauca, después de revisar la información registrada y los soportes adjuntos en la Plataforma del Sistema Maestro por su parte como postulado y preseleccionado, procede a informar el cumplimiento o No cumplimiento de los requisitos. El agendamiento y comunicación de resultado se realizará a través de medios virtuales (el correo electrónico y/o mensaje texto al celular que fueron registrados en plataforma del sistema maestro)')
    sleep(1)

    fecha_Button = driver.find_element(By.XPATH, '//*[@id="FormAgenda:idInputFecha"]/button/span[1]')
    fecha_Button.click()
    sleep(1)

    hora_Button = driver.find_element(By.XPATH, '//*[@id="ui-datepicker-div"]/div[2]/dl/dd[2]/div/span')
    hora_Button.click()
    for i in range(int(hora)):
        hora_Button.send_keys(u'\ue014')

    minuto_Button = driver.find_element(By.XPATH, '//*[@id="ui-datepicker-div"]/div[2]/dl/dd[3]/div/span')
    minuto_Button.click()
    for i in range(int(minuto)):
        minuto_Button.send_keys(u'\ue014')

    #fecha_Button = driver.find_element(By.XPATH, '//*[@id="FormAgenda:idInputFecha"]/button/span[1]')
    #fecha_Button.click()
    #sleep(1)

    #cancelar_Button = driver.find_element(By.XPATH, '//*[@id="FormAgenda:cancelarEle"]/span[2]')
    #cancelar_Button.click()

    guardar_Button  = driver.find_element(By.XPATH, '//*[@id="FormAgenda:aceptarEle"]/span[2]')
    guardar_Button.click()
    sleep(4)

    #regresar_Button = driver.find_element(By.XPATH, '//*[@id="accordion:cancelButton"]/span[2]')
    #regresar_Button.click()



print('A continuacion introduczca la hora de agendamiento, primero escriba la hora solamente, y luego en otra entrada el minuto')
hora = input('escriba la hora de agendamiento en formato 24Hrs: ')
minuto = input('ahora escriba el minuto exacto (del 0 al 59): ')
minutoInicial = minuto

for i in range(len(vacantesID)):

    codeInput = str(vacantesID[i])
    areaInput = areas[i]
    print(areaInput)
    print(codeInput)
    print()

    inputAreaCodigo()
    try:
        #Preseleccion() #desactivar si ya estan preseleccionadas
        preselect = str(input('Ya se realizó la preselección?? si/no:  '))
        preselect.lower()

    except selenium.common.exceptions.ElementNotInteractableException:
        print('Ya se realizo preseleccion, continuamos con agendamiento')

    if preselect == "si":
        try:
            Agendar()
            input('ya hizo la seleccion y el pantallazo del seleccionado? si/no ')

        except selenium.common.exceptions.ElementClickInterceptedException:
            print('Ya se realizo agendamiento, continuamos con otra vacante')

    #pantalla = input('Ya se realizó la selección y pantallazo ?? si/no:  ')

    sleep(3)

    home_button = driver.find_element(By.XPATH, '//*[@id="closeSesison:j_idt37"]')
    home_button.click()
    sleep(3)
    minuto = int(minuto) + 3

print(f'Las vacantes se agendaron con éxito a partir de las {hora}:{minutoInicial}. Atentamente Luis K Muñoz')
