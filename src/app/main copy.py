import pandas as pd
import selenium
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
import os

load_dotenv("config/.env")

USER = os.getenv("USER")
PASSWORD = os.getenv("PASSWORD")

opts = Options()
opts.add_argument("user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/113.0.0.0 Safari/537.36")
driver = webdriver.Chrome(options=opts)

def loginSisma():
    driver.get('https://sistemamaestro.mineducacion.gov.co/SistemaMaestro/login.xhtml')
    user = USER
    password = PASSWORD
    sleep(2)
    # Obtengo los inputs de usuario y password
    input_user = WebDriverWait(driver, 4).until(
        EC.presence_of_element_located((By.XPATH, '//*[@id="formlogin:j_idt64:inputLogin"]')))
    input_user.send_keys(user)
    sleep(0.5)
    input_pass = WebDriverWait(driver, 4).until(
        EC.presence_of_element_located((By.XPATH, '//*[@id="formlogin:j_idt64:inputPassword"]')))
    input_pass.send_keys(password)
    sleep(0.5)
    # Obtengo el boton de login
    login_button = driver.find_element(By.XPATH, '//*[@id="formlogin:j_idt64:butLoggear"]/span[2]')
    login_button.click()  # Le doy click
    sleep(5)
    # se repite el proceso porque así funciona la página
    input_user = WebDriverWait(driver, 4).until(
        EC.presence_of_element_located((By.XPATH, '//*[@id="formlogin:j_idt64:inputLogin"]')))
    input_user.send_keys(user)
    sleep(0.5)
    # Obtengo los inputs de usuario (linea 28) y password
    input_pass = WebDriverWait(driver, 4).until(
        EC.presence_of_element_located((By.XPATH, '//*[@id="formlogin:j_idt64:inputPassword"]')))
    input_pass.send_keys(password)
    sleep(0.5)
    # Obtengo el boton de login
    login_button = driver.find_element(By.XPATH, '//*[@id="formlogin:j_idt64:butLoggear"]/span[2]')
    login_button.click()  # Le doy click
    sleep(3)

vacantes = []
areas = []
municipios = []
establecimientos = []
sedes = []
puntajes = []
cedulas = []
nombres = []
apellidos = []
nacimientos = []
residencias = []
direcciones = []
celulares = []
celulares2 = []
correos = []
correos2 = []

def RecogerTodo():

    def scrapVacante():
        idVacante = driver.find_element(By.XPATH, '//*[@id="accordion:idInputTextIdVacante"]')
        vacante = idVacante.get_attribute('value')
        print(vacante)
        vacantes.append(vacante)

        Area = driver.find_element(By.XPATH, '//*[@id="accordion:idInputTextNameTera"]')
        area = Area.get_attribute('value')
        print(area)
        areas.append(area)

        municip = driver.find_element(By.XPATH, '//*[@id="accordion:paramMun"]')
        municipio = municip.get_attribute('value')
        print(municipio)
        municipios.append(municipio)

        school = driver.find_element(By.XPATH, '//*[@id="accordion:idInputTextName"]')
        Establecimiento = school.get_attribute('value')
        print(Establecimiento)
        establecimientos.append(Establecimiento)

        site = driver.find_element(By.XPATH, '//*[@id="accordion:paramZona"]')
        sede = site.get_attribute('value')
        print(sede)
        sedes.append(sede)

    def scrapPuntaje():
        point1 = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewValores:tblCandidatos_data"]/tr[1]/td[7]')
        puntaje = point1.text
        # print(puntaje)
        puntajes.append(puntaje)

        try:
            point2 = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewValores:tblCandidatos_data"]/tr[2]/td[7]')
            puntaje = point2.text
            # print(puntaje)
            puntajes.append(puntaje)
        except selenium.common.exceptions.NoSuchElementException:
            puntajes.append(0)

        try:
            # si la vacante tiene solo dos preselccionados poner en comillas el siguiente codigo:
            point3 = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewValores:tblCandidatos_data"]/tr[3]/td[7]')
            puntaje = point3.text
            # print(puntaje)
            puntajes.append(puntaje)
        except selenium.common.exceptions.NoSuchElementException:
            puntajes.append(0)

    def scrapPostulado():
        id = driver.find_element(By.XPATH, '//*[@id="accordion:acordBasic:idInputTextNroDocument"]')
        cedula = id.get_attribute('value')
        print(cedula)
        cedulas.append(cedula)

        name = driver.find_element(By.XPATH, '//*[@id="accordion:acordBasic:idInputTextName"]')
        nombre = name.get_attribute('value')
        print(nombre)
        nombres.append(nombre)

        lastname = driver.find_element(By.XPATH, '//*[@id="accordion:acordBasic:idInputTextFirstLastNam"]')
        apellido = lastname.get_attribute('value')
        print(apellido)
        apellidos.append(apellido)

        birthPlace = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputCiudadNacimiento_label"]')
        lugar_Nacimiento = birthPlace.text
        print(lugar_Nacimiento)
        nacimientos.append(lugar_Nacimiento)

        residence_Place = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputCiudad_label"]')
        lugar_Residencia = residence_Place.text
        print(lugar_Residencia)
        residencias.append(lugar_Residencia)

        direction = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputTextDireccion"]')
        direccion = direction.get_attribute('value')
        print(direccion)
        direcciones.append(direccion)

        telephone = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputTextCelular"]')
        celular = telephone.get_attribute('value')
        print(celular)
        celulares.append(celular)
        telephoneTwo = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputTextCelular2"]')
        celular_2 = telephoneTwo.get_attribute('value')
        print(celular_2)
        celulares2.append(celular_2)

        email = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputTextEmail"]')
        correo = email.get_attribute('value')
        print(correo)
        correos.append(correo)
        emailTwo = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputTextEmail2"]')
        correo_2 = emailTwo.get_attribute('value')
        print(correo_2)
        correos2.append(correo_2)

    # def areasSizes():

    # areasSizes()

    def scrapAllPostulados():
        scrapVacante()

        # SCRAP PUNTAJE
        scrapPuntaje()

        postuladoUno_Button = driver.find_element(By.ID, 'accordion:tabViewValores:tblCandidatos:0:j_idt199')
        postuladoUno_Button.click()
        sleep(3)
        driver.switch_to.window(driver.window_handles[1])

        # SCRAP_POSTULADOS
        scrapPostulado()

        driver.close()

        driver.switch_to.window(driver.window_handles[0])

        # SCRAP_VACANTE
        scrapVacante()

        try:
            postuladoDos_Button = driver.find_element(By.ID, 'accordion:tabViewValores:tblCandidatos:1:j_idt199')
            postuladoDos_Button.click()
            sleep(3)
            driver.switch_to.window(driver.window_handles[1])

            sleep(3)

            scrapPostulado()

            driver.close()
            driver.switch_to.window(driver.window_handles[0])
        except selenium.common.exceptions.NoSuchElementException:
            cedula = 0
            cedulas.append(cedula)
            nombre = "na"
            nombres.append(nombre)
            apellido = "na"
            print(nombre + " " + apellido)
            apellidos.append(apellido)
            lugar_Nacimiento = "na"
            nacimientos.append(lugar_Nacimiento)
            lugar_Residencia = "na"
            residencias.append(lugar_Residencia)
            direccion = "na"
            direcciones.append(direccion)
            celular = 0
            celulares.append(celular)
            celular_2 = 0
            celulares2.append(celular_2)
            correo = "na"
            correos.append(correo)
            correo_2 = "na"
            correos2.append(correo_2)

        scrapVacante()

        # si la vacante tiene solo dos preselccionados poner en comillas el siguiente codigo:
        try:
            postuladoTres_Button = driver.find_element(By.ID, 'accordion:tabViewValores:tblCandidatos:2:j_idt199')
            postuladoTres_Button.click()
            sleep(3)
            driver.switch_to.window(driver.window_handles[1])

            sleep(2)
            scrapPostulado()

            driver.close()
            driver.switch_to.window(driver.window_handles[0])
        except selenium.common.exceptions.NoSuchElementException:
            cedula = 0
            cedulas.append(cedula)
            nombre = "na"
            nombres.append(nombre)
            apellido = "na"
            print(nombre + " " + apellido)
            apellidos.append(apellido)
            lugar_Nacimiento = "na"
            nacimientos.append(lugar_Nacimiento)
            lugar_Residencia = "na"
            residencias.append(lugar_Residencia)
            direccion = "na"
            direcciones.append(direccion)
            celular = 0
            celulares.append(celular)
            celular_2 = 0
            celulares2.append(celular_2)
            correo = "na"
            correos.append(correo)
            correo_2 = "na"
            correos2.append(correo_2)


    ordenVacantes_button = driver.find_element(By.XPATH,
                                               '//*[@id="accordion:resultados:tblVacantesAgrup:j_idt78"]/span[1]')
    ordenVacantes_button.click()
    ordenVacantes_button.click()
    sleep(3)

    from bs4 import BeautifulSoup
    body = driver.execute_script("return document.body")
    source = body.get_attribute('innerHTML')
    soup = BeautifulSoup(source, 'html.parser')
    sizer = soup.find('tbody', id="accordion:resultados:tblVacantesAgrup_data")
    sizerScrap = []

    for td in sizer.find_all('tr'):
        row = [i.text for i in td.find_all('td')]
        sizerScrap.append(row)

    page2_button = driver.find_element(By.XPATH,
                                       '//*[@id="accordion:resultados:tblVacantesAgrup_paginator_bottom"]/span/a[2]')
    page2_button.click()
    sleep(2)

    body = driver.execute_script("return document.body")
    source = body.get_attribute('innerHTML')
    soup = BeautifulSoup(source, 'html.parser')
    sizer = soup.find('tbody', id="accordion:resultados:tblVacantesAgrup_data")

    for td in sizer.find_all('tr'):
        row = [i.text for i in td.find_all('td')]
        sizerScrap.append(row)

    import pandas as pd
    sizerAll = pd.DataFrame(sizerScrap)
    columns = ['DPTO', 'AREA', 'VACANTESABIERTAS', 'TOTALCAUCA']
    sizerAll.columns = columns
    areaSize = []
    areaSize = sizerAll['VACANTESABIERTAS']
    print(areaSize)

    page1_button = driver.find_element(By.XPATH,
                                       '//*[@id="accordion:resultados:tblVacantesAgrup_paginator_top"]/span/a[1]')
    page1_button.click()
    sleep(2)

    pathAreas = '//*[@id="accordion:resultados:tblVacantesAgrup_data"]/tr['

    Page = 1
    for a in range(20):

        ordenVacantes_button = driver.find_element(By.XPATH,
                                                   '//*[@id="accordion:resultados:tblVacantesAgrup:j_idt78"]/span[1]')
        ordenVacantes_button.click()
        ordenVacantes_button.click()
        sleep(3)

        k = a

        if a > 9:  # condicional para pasar a la página 2 y revisar las vacantes
            page2_button = driver.find_element(By.XPATH,
                                               '//*[@id="accordion:resultados:tblVacantesAgrup_paginator_bottom"]/span/a[2]')
            page2_button.click()
            a = a - 10
            Page = 2
            sleep(3)

        j = str(a + 1)
        # selecciono el área de a
        # areaIterar = area+1
        # j = str(areaIterar)

        # k = a

        areaSelect_button = driver.find_element(By.XPATH, pathAreas + j + "]")
        areaSelect_button.click()
        sleep(4)
        input_estate = WebDriverWait(driver, 4).until(
            EC.presence_of_element_located((By.XPATH, '//*[@id="accordion:resultados:tblVacantes:j_idt128:filter"]')))
        input_estate.send_keys("AB")

        loopSize = int(areaSize[k])
        print('El tamano del ciclo segun el numero de vacantes es: ' + areaSize[k])

        if loopSize == 0:
            listSize = 0

        listaTamano = list(range(loopSize))
        listSize = len(listaTamano)

        mainURL = '//*[@id="accordion:resultados:tblVacantes_data"]/tr['

        if listSize > 0:

            for n in range(listSize):
                # n=n+9

                ordenVacantes_button = driver.find_element(By.XPATH,
                                                           '//*[@id="accordion:resultados:tblVacantesAgrup:j_idt78"]/span[1]')
                ordenVacantes_button.click()
                ordenVacantes_button.click()
                sleep(3)

                if Page == 2:  # condicional para pasar a la página 2 y revisar las vacantes
                    page2_button = driver.find_element(By.XPATH,
                                                       '//*[@id="accordion:resultados:tblVacantesAgrup_paginator_bottom"]/span/a[2]')
                    page2_button.click()
                    sleep(3)

                areaSelect_button = driver.find_element(By.XPATH, pathAreas + j + "]")
                areaSelect_button.click()
                sleep(4)
                input_estate = WebDriverWait(driver, 4).until(
                    EC.presence_of_element_located(
                        (By.XPATH, '//*[@id="accordion:resultados:tblVacantes:j_idt128:filter"]')))
                input_estate.send_keys("AB")
                sleep(4)

                # selecciono el área en la que estamos trabajando

                # i=n+1

                if n > 9:  # nuevo cambio: condicional para pasar a la página 2 y revisar las vacantes  //*[@id="accordion:resultados:tblVacantes_paginator_top"]/span/a[2]
                    page2_button = driver.find_element(By.XPATH,
                                                       '//*[@id="accordion:resultados:tblVacantes_paginator_top"]/span/a[2]')
                    page2_button.click()
                    # i = i-10
                    # i = str(i)
                    n = n - 10
                    sleep(2)

                i = str(n + 1)

                vacante_Button = driver.find_element(By.XPATH, mainURL + i + "]")
                vacante_Button.click()
                sleep(4)

                # scraping de la vacante

                scrapAllPostulados()

                # regresar al home de la pagina para iniciar de nuevo con otra vacante
                home_button = driver.find_element(By.XPATH, '//*[@id="closeSesison:j_idt37"]')
                home_button.click()
                sleep(3)

    df = pd.DataFrame()
    df.insert(0, 'ID_VACANTE', vacantes, allow_duplicates=False)
    df.insert(1, 'AREA', areas, allow_duplicates=False)
    df.insert(2, 'MUNICIPIO', municipios, allow_duplicates=False)
    df.insert(3, 'Establecimiento', establecimientos, allow_duplicates=False)
    df.insert(4, 'Sede', sedes, allow_duplicates=False)
    df.insert(5, 'Identificacion', cedulas, allow_duplicates=False)
    df.insert(6, 'Nombre', nombres, allow_duplicates=False)
    df.insert(7, 'Apellido', apellidos, allow_duplicates=False)
    df.insert(8, 'Puntaje', puntajes, allow_duplicates=False)
    df.insert(9, 'Lugar_Nacimiento', nacimientos, allow_duplicates=False)
    df.insert(10, 'Lugar_Residencia', residencias, allow_duplicates=False)
    df.insert(11, 'Direccion', direcciones, allow_duplicates=False)
    df.insert(12, 'Celular', celulares, allow_duplicates=False)
    df.insert(13, 'Celular2', celulares2, allow_duplicates=False)
    df.insert(14, 'Correo_Electronico', correos, allow_duplicates=False)
    df.insert(15, 'Correo_Electronico2', correos2, allow_duplicates=False)
    df.insert(16, 'space', " ", allow_duplicates=False)

    fullName = df.Nombre + df.space + df.Apellido
    df.insert(6, 'Nombre_completo', fullName, allow_duplicates=False)
    del df['Nombre']
    del df['Apellido']
    del df['space']

    df.head(5)
    ficheroActual = os.getcwd()
    df.to_excel(ficheroActual + '/resultado.xlsx', index=False)

    print("Los datos se han recopilado con éxito, Atentamente Luis K Muñoz")

def RecogerUnaVacante():

    def scrapPostulado():
        id = driver.find_element(By.XPATH, '//*[@id="accordion:acordBasic:idInputTextNroDocument"]')
        cedula = id.get_attribute('value')
        # print(cedula)
        cedulas.append(cedula)
        name = driver.find_element(By.XPATH, '//*[@id="accordion:acordBasic:idInputTextName"]')
        nombre = name.get_attribute('value')
        # print(nombre)
        nombres.append(nombre)
        lastname = driver.find_element(By.XPATH, '//*[@id="accordion:acordBasic:idInputTextFirstLastNam"]')
        apellido = lastname.get_attribute('value')
        print(nombre + " " + apellido)
        apellidos.append(apellido)
        birthPlace = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputCiudadNacimiento_label"]')
        lugar_Nacimiento = birthPlace.text
        # print(lugar_Nacimiento)
        nacimientos.append(lugar_Nacimiento)
        residence_Place = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputCiudad_label"]')
        lugar_Residencia = residence_Place.text
        # print(lugar_Residencia)
        residencias.append(lugar_Residencia)
        direction = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputTextDireccion"]')
        direccion = direction.get_attribute('value')
        # print(direccion)
        direcciones.append(direccion)
        telephone = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputTextCelular"]')
        celular = telephone.get_attribute('value')
        # print(celular)
        celulares.append(celular)
        telephoneTwo = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputTextCelular2"]')
        celular_2 = telephoneTwo.get_attribute('value')
        # print(celular_2)
        celulares2.append(celular_2)
        email = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputTextEmail"]')
        correo = email.get_attribute('value')
        # print(correo)
        correos.append(correo)
        emailTwo = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputTextEmail2"]')
        correo_2 = emailTwo.get_attribute('value')
        # print(correo_2)
        correos2.append(correo_2)

    def scrapVacante():
        idVacante = driver.find_element(By.XPATH, '//*[@id="accordion:idInputTextIdVacante"]')
        vacante = idVacante.get_attribute('value')
        # print(vacante)
        vacantes.append(vacante)

        Area = driver.find_element(By.XPATH, '//*[@id="accordion:idInputTextNameTera"]')
        area = Area.get_attribute('value')
        # print(area)
        areas.append(area)

        municip = driver.find_element(By.XPATH, '//*[@id="accordion:paramMun"]')
        municipio = municip.get_attribute('value')
        # print(municipio)
        municipios.append(municipio)

        school = driver.find_element(By.XPATH, '//*[@id="accordion:idInputTextName"]')
        Establecimiento = school.get_attribute('value')
        # print(Establecimiento)
        establecimientos.append(Establecimiento)

        site = driver.find_element(By.XPATH, '//*[@id="accordion:paramZona"]')
        sede = site.get_attribute('value')
        # print(sede)
        sedes.append(sede)

    def scrapPuntaje():
        point1 = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewValores:tblCandidatos_data"]/tr[1]/td[7]')
        puntaje = point1.text
        # print(puntaje)
        puntajes.append(puntaje)

        try:
            point2 = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewValores:tblCandidatos_data"]/tr[2]/td[7]')
            puntaje = point2.text
            # print(puntaje)
            puntajes.append(puntaje)
        except selenium.common.exceptions.NoSuchElementException:
            puntajes.append(0)

        try:
            # si la vacante tiene solo dos preselccionados poner en comillas el siguiente codigo:
            point3 = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewValores:tblCandidatos_data"]/tr[3]/td[7]')
            puntaje = point3.text
            # print(puntaje)
            puntajes.append(puntaje)
        except selenium.common.exceptions.NoSuchElementException:
            puntajes.append(0)

    def scrapAllPostulados():
        scrapVacante()

        # SCRAP PUNTAJE
        scrapPuntaje()

        postuladoUno_Button = driver.find_element(By.ID, 'accordion:tabViewValores:tblCandidatos:0:j_idt199')
        postuladoUno_Button.click()
        sleep(3)
        driver.switch_to.window(driver.window_handles[1])

        # SCRAP_POSTULADOS
        scrapPostulado()

        driver.close()

        driver.switch_to.window(driver.window_handles[0])

        # SCRAP_VACANTE
        scrapVacante()

        try:
            postuladoDos_Button = driver.find_element(By.ID, 'accordion:tabViewValores:tblCandidatos:1:j_idt199')
            postuladoDos_Button.click()
            sleep(3)
            driver.switch_to.window(driver.window_handles[1])

            sleep(3)

            scrapPostulado()

            driver.close()
            driver.switch_to.window(driver.window_handles[0])
        except selenium.common.exceptions.NoSuchElementException:
            cedula = 0
            cedulas.append(cedula)
            nombre = "na"
            nombres.append(nombre)
            apellido = "na"
            print(nombre + " " + apellido)
            apellidos.append(apellido)
            lugar_Nacimiento = "na"
            nacimientos.append(lugar_Nacimiento)
            lugar_Residencia = "na"
            residencias.append(lugar_Residencia)
            direccion = "na"
            direcciones.append(direccion)
            celular = 0
            celulares.append(celular)
            celular_2 = 0
            celulares2.append(celular_2)
            correo = "na"
            correos.append(correo)
            correo_2 = "na"
            correos2.append(correo_2)

        scrapVacante()

        # si la vacante tiene solo dos preselccionados poner en comillas el siguiente codigo:
        try:
            postuladoTres_Button = driver.find_element(By.ID, 'accordion:tabViewValores:tblCandidatos:2:j_idt199')
            postuladoTres_Button.click()
            sleep(3)
            driver.switch_to.window(driver.window_handles[1])

            sleep(2)
            scrapPostulado()

            driver.close()
            driver.switch_to.window(driver.window_handles[0])
        except selenium.common.exceptions.NoSuchElementException:
            cedula = 0
            cedulas.append(cedula)
            nombre = "na"
            nombres.append(nombre)
            apellido = "na"
            print(nombre + " " + apellido)
            apellidos.append(apellido)
            lugar_Nacimiento = "na"
            nacimientos.append(lugar_Nacimiento)
            lugar_Residencia = "na"
            residencias.append(lugar_Residencia)
            direccion = "na"
            direcciones.append(direccion)
            celular = 0
            celulares.append(celular)
            celular_2 = 0
            celulares2.append(celular_2)
            correo = "na"
            correos.append(correo)
            correo_2 = "na"
            correos2.append(correo_2)

    def inputAreaCodigo():
        areaInput = input("Escriba el área de la vacante: ")
        print(areaInput)
        codeInput = input("escriba el Código ID de la vacante: ")
        print(codeInput)

        input_area = WebDriverWait(driver, 4).until(
            EC.presence_of_element_located(
                (By.XPATH, '//*[@id="accordion:resultados:tblVacantesAgrup:j_idt75:filter"]')))
        input_area.send_keys(areaInput)
        sleep(6)

        areaSelect_button = driver.find_element(By.XPATH, '//*[@id="accordion:resultados:tblVacantesAgrup_data"]')
        areaSelect_button.click()
        sleep(10)

        input_codigo = WebDriverWait(driver, 4).until(
            EC.presence_of_element_located((By.XPATH, '//*[@id="accordion:resultados:tblVacantes:j_idt98:filter"]')))
        input_codigo.send_keys(codeInput)
        sleep(6)

        vacante_Button = driver.find_element(By.XPATH, '//*[@id="accordion:resultados:tblVacantes_data"]/tr')
        vacante_Button.click()
        sleep(4)

    inputAreaCodigo()

    scrapAllPostulados()

    home_button = driver.find_element(By.XPATH, '//*[@id="closeSesison:j_idt37"]')
    home_button.click()
    sleep(3)

    moreData = input("Desea recoger datos de otra vacante? si/no:  ")

    while moreData == "si":
        inputAreaCodigo()
        scrapAllPostulados()
        home_button = driver.find_element(By.XPATH, '//*[@id="closeSesison:j_idt37"]')
        home_button.click()
        sleep(3)
        moreData = input("Desea recoger datos de otra vacante? si/no:  ")

def RecogerVacanteslistado():
    path = os.getcwd()
    pathArchivoVacantes = path + '/listado_recogervacantes.xlsx'
    datosVacantes = pd.read_excel(pathArchivoVacantes)
    dataVacantes = pd.DataFrame(datosVacantes)
    vacantesID = dataVacantes['ID']
    areaslistado = dataVacantes['area']

    def scrapPostulado():
        id = WebDriverWait(driver, 40).until(
            EC.presence_of_element_located(
                (By.XPATH, '//*[@id="accordion:acordBasic:idInputTextNroDocument"]')))
        #id = driver.find_element(By.XPATH, '//*[@id="accordion:acordBasic:idInputTextNroDocument"]')
        cedula = id.get_attribute('value')
        # print(cedula)
        cedulas.append(cedula)
        name = driver.find_element(By.XPATH, '//*[@id="accordion:acordBasic:idInputTextName"]')
        nombre = name.get_attribute('value')
        # print(nombre)
        nombres.append(nombre)
        lastname = driver.find_element(By.XPATH, '//*[@id="accordion:acordBasic:idInputTextFirstLastNam"]')
        apellido = lastname.get_attribute('value')
        print(nombre + " " + apellido)
        apellidos.append(apellido)
        birthPlace = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputCiudadNacimiento_label"]')
        lugar_Nacimiento = birthPlace.text
        # print(lugar_Nacimiento)
        nacimientos.append(lugar_Nacimiento)
        residence_Place = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputCiudad_label"]')
        lugar_Residencia = residence_Place.text
        # print(lugar_Residencia)
        residencias.append(lugar_Residencia)
        direction = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputTextDireccion"]')
        direccion = direction.get_attribute('value')
        # print(direccion)
        direcciones.append(direccion)
        telephone = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputTextCelular"]')
        celular = telephone.get_attribute('value')
        # print(celular)
        celulares.append(celular)
        telephoneTwo = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputTextCelular2"]')
        celular_2 = telephoneTwo.get_attribute('value')
        # print(celular_2)
        celulares2.append(celular_2)
        email = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputTextEmail"]')
        correo = email.get_attribute('value')
        # print(correo)
        correos.append(correo)
        emailTwo = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputTextEmail2"]')
        correo_2 = emailTwo.get_attribute('value')
        # print(correo_2)
        correos2.append(correo_2)

    def scrapVacante():
        idVacante = driver.find_element(By.XPATH, '//*[@id="accordion:idInputTextIdVacante"]')
        vacante = idVacante.get_attribute('value')
        # print(vacante)
        vacantes.append(vacante)

        Area = driver.find_element(By.XPATH, '//*[@id="accordion:idInputTextNameTera"]')
        area = Area.get_attribute('value')
        # print(area)
        areas.append(area)

        municip = driver.find_element(By.XPATH, '//*[@id="accordion:paramMun"]')
        municipio = municip.get_attribute('value')
        # print(municipio)
        municipios.append(municipio)

        school = driver.find_element(By.XPATH, '//*[@id="accordion:idInputTextName"]')
        Establecimiento = school.get_attribute('value')
        # print(Establecimiento)
        establecimientos.append(Establecimiento)

        site = driver.find_element(By.XPATH, '//*[@id="accordion:paramZona"]')
        sede = site.get_attribute('value')
        # print(sede)
        sedes.append(sede)

    def scrapPuntaje():
        point1 = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewValores:tblCandidatos_data"]/tr[1]/td[7]')
        puntaje = point1.text
        # print(puntaje)
        puntajes.append(puntaje)

        try:
            point2 = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewValores:tblCandidatos_data"]/tr[2]/td[7]')
            puntaje = point2.text
            # print(puntaje)
            puntajes.append(puntaje)
        except selenium.common.exceptions.NoSuchElementException:
            puntajes.append(0)

        try:
            # si la vacante tiene solo dos preselccionados poner en comillas el siguiente codigo:
            point3 = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewValores:tblCandidatos_data"]/tr[3]/td[7]')
            puntaje = point3.text
            # print(puntaje)
            puntajes.append(puntaje)
        except selenium.common.exceptions.NoSuchElementException:
            puntajes.append(0)

        # si la vacante tiene solo dos preselccionados usar el siguiente codigo:
        #puntajes.append(0)

    def scrapAllPostulados():
        scrapVacante()

        # SCRAP PUNTAJE
        scrapPuntaje()

        try:
            postuladoUno_Button = driver.find_element(By.ID, 'accordion:tabViewValores:tblCandidatos:0:j_idt199')
            postuladoUno_Button.click()
            sleep(3)
            driver.switch_to.window(driver.window_handles[1])

            # SCRAP_POSTULADOS
            scrapPostulado()

            driver.close()

            driver.switch_to.window(driver.window_handles[0])

        except selenium.common.exceptions.NoSuchElementException:
            cedula = 0
            cedulas.append(cedula)
            nombre = "na"
            nombres.append(nombre)
            apellido = "na"
            print(nombre + " " + apellido)
            apellidos.append(apellido)
            lugar_Nacimiento = "na"
            nacimientos.append(lugar_Nacimiento)
            lugar_Residencia = "na"
            residencias.append(lugar_Residencia)
            direccion = "na"
            direcciones.append(direccion)
            celular = 0
            celulares.append(celular)
            celular_2 = 0
            celulares2.append(celular_2)
            correo = "na"
            correos.append(correo)
            correo_2 = "na"
            correos2.append(correo_2)

        # SCRAP_VACANTE
        scrapVacante()

        try:
            postuladoDos_Button = driver.find_element(By.ID, 'accordion:tabViewValores:tblCandidatos:1:j_idt199')
            postuladoDos_Button.click()
            sleep(3)
            driver.switch_to.window(driver.window_handles[1])

            sleep(3)

            scrapPostulado()

            driver.close()
            driver.switch_to.window(driver.window_handles[0])
        except selenium.common.exceptions.NoSuchElementException:
            cedula = 0
            cedulas.append(cedula)
            nombre = "na"
            nombres.append(nombre)
            apellido = "na"
            print(nombre + " " + apellido)
            apellidos.append(apellido)
            lugar_Nacimiento = "na"
            nacimientos.append(lugar_Nacimiento)
            lugar_Residencia = "na"
            residencias.append(lugar_Residencia)
            direccion = "na"
            direcciones.append(direccion)
            celular = 0
            celulares.append(celular)
            celular_2 = 0
            celulares2.append(celular_2)
            correo = "na"
            correos.append(correo)
            correo_2 = "na"
            correos2.append(correo_2)

        scrapVacante()

        # si la vacante tiene solo dos preselccionados poner en comillas el siguiente codigo:
        try:
            postuladoTres_Button = driver.find_element(By.ID, 'accordion:tabViewValores:tblCandidatos:2:j_idt199')
            postuladoTres_Button.click()
            sleep(3)
            driver.switch_to.window(driver.window_handles[1])

            sleep(2)
            scrapPostulado()

            driver.close()
            driver.switch_to.window(driver.window_handles[0])
        except selenium.common.exceptions.NoSuchElementException:
            cedula = 0
            cedulas.append(cedula)
            nombre = "na"
            nombres.append(nombre)
            apellido = "na"
            print(nombre + " " + apellido)
            apellidos.append(apellido)
            lugar_Nacimiento = "na"
            nacimientos.append(lugar_Nacimiento)
            lugar_Residencia = "na"
            residencias.append(lugar_Residencia)
            direccion = "na"
            direcciones.append(direccion)
            celular = 0
            celulares.append(celular)
            celular_2 = 0
            celulares2.append(celular_2)
            correo = "na"
            correos.append(correo)
            correo_2 = "na"
            correos2.append(correo_2)


        # si la vacante tiene solo dos preselccionados usar el siguiente codigo:
        """cedula = 0
        cedulas.append(cedula)
        nombre = "na"
        nombres.append(nombre)
        apellido = "na"
        print(nombre + " " + apellido)
        apellidos.append(apellido)
        lugar_Nacimiento = "na"
        nacimientos.append(lugar_Nacimiento)
        lugar_Residencia = "na"
        residencias.append(lugar_Residencia)
        direccion = "na"
        direcciones.append(direccion)
        celular = 0
        celulares.append(celular)
        celular_2 = 0
        celulares2.append(celular_2)
        correo = "na"
        correos.append(correo)
        correo_2 = "na"
        correos2.append(correo_2)"""

    def exportData():
        df = pd.DataFrame()
        df.insert(0, 'ID_VACANTE', vacantes, allow_duplicates=False)
        df.insert(1, 'AREA', areas, allow_duplicates=False)
        df.insert(2, 'MUNICIPIO', municipios, allow_duplicates=False)
        df.insert(3, 'Establecimiento', establecimientos, allow_duplicates=False)
        df.insert(4, 'Sede', sedes, allow_duplicates=False)
        df.insert(5, 'Identificacion', cedulas, allow_duplicates=False)
        df.insert(6, 'Nombre', nombres, allow_duplicates=False)
        df.insert(7, 'Apellido', apellidos, allow_duplicates=False)
        df.insert(8, 'Puntaje', puntajes, allow_duplicates=False)
        df.insert(9, 'Lugar_Nacimiento', nacimientos, allow_duplicates=False)
        df.insert(10, 'Lugar_Residencia', residencias, allow_duplicates=False)
        df.insert(11, 'Direccion', direcciones, allow_duplicates=False)
        df.insert(12, 'Celular', celulares, allow_duplicates=False)
        df.insert(13, 'Celular2', celulares2, allow_duplicates=False)
        df.insert(14, 'Correo_Electronico', correos, allow_duplicates=False)
        df.insert(15, 'Correo_Electronico2', correos2, allow_duplicates=False)
        df.insert(16, 'space', " ", allow_duplicates=False)

        fullName = df.Nombre + df.space + df.Apellido
        df.insert(6, 'Nombre_completo', fullName, allow_duplicates=False)
        del df['Nombre']
        del df['Apellido']
        del df['space']

        df.head(5)
        ficheroActual = os.getcwd()
        df.to_excel(ficheroActual + '/resultado.xlsx', index=False)

        # IR A LA PAGINA DE LA VACANTE

    def inputAreaCodigo():
        input_area = WebDriverWait(driver, 4).until(
            EC.presence_of_element_located(
                (By.XPATH, '//*[@id="accordion:resultados:tblVacantesAgrup:j_idt75:filter"]')))
        input_area.send_keys(areaInput)
        sleep(3)

        areaSelect_button = driver.find_element(By.XPATH, '//*[@id="accordion:resultados:tblVacantesAgrup_data"]')
        areaSelect_button.click()
        sleep(40)

        input_codigo = WebDriverWait(driver, 30).until(
            EC.presence_of_element_located((By.XPATH, '//*[@id="accordion:resultados:tblVacantes:j_idt98:filter"]')))
        input_codigo.click()
        input_codigo.send_keys(codeInput)
        sleep(3)

        vacante_Button = driver.find_element(By.XPATH, '//*[@id="accordion:resultados:tblVacantes_data"]/tr')
        vacante_Button.click()
        sleep(10)

    home_button = driver.find_element(By.XPATH, '//*[@id="closeSesison:j_idt37"]')
    home_button.click()
    sleep(3)

    for i in range(len(vacantesID)):
        codeInput = str(vacantesID[i])
        areaInput = areaslistado[i]
        print(areaInput)
        print(codeInput)
        print()
        try:
            inputAreaCodigo()
        except selenium.common.exceptions.ElementClickInterceptedException:
            print(f"error clic interception en la vacante {codeInput}, en el proceso input area codigo, continuamos ")

        try:
            scrapAllPostulados()
        except selenium.common.exceptions.ElementClickInterceptedException:
            print(f"error clic interception en la vacante {codeInput}, en el proceso scrap postulados, continuamos ")

        try:
            home_button = driver.find_element(By.XPATH, '//*[@id="closeSesison:j_idt37"]')
            home_button.click()
            sleep(3)
        except selenium.common.exceptions.ElementClickInterceptedException:
            print("error clic interception, continuamos")
            back_button = driver.find_element(By.XPATH, '// *[ @ id = "accordion:cancelButton"]')
            back_button.click()
            sleep(3)

        """home_button = driver.find_element(By.XPATH, '//*[@id="closeSesison:j_idt37"]')
        home_button.click()
        sleep(3)"""

def RecogerUnArea():

    def scrapPostulado():
        id = driver.find_element(By.XPATH, '//*[@id="accordion:acordBasic:idInputTextNroDocument"]')
        cedula = id.get_attribute('value')
        # print(cedula)
        cedulas.append(cedula)
        name = driver.find_element(By.XPATH, '//*[@id="accordion:acordBasic:idInputTextName"]')
        nombre = name.get_attribute('value')
        # print(nombre)
        nombres.append(nombre)
        lastname = driver.find_element(By.XPATH, '//*[@id="accordion:acordBasic:idInputTextFirstLastNam"]')
        apellido = lastname.get_attribute('value')
        print(nombre + " " + apellido)
        apellidos.append(apellido)
        birthPlace = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputCiudadNacimiento_label"]')
        lugar_Nacimiento = birthPlace.text
        # print(lugar_Nacimiento)
        nacimientos.append(lugar_Nacimiento)
        residence_Place = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputCiudad_label"]')
        lugar_Residencia = residence_Place.text
        # print(lugar_Residencia)
        residencias.append(lugar_Residencia)
        direction = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputTextDireccion"]')
        direccion = direction.get_attribute('value')
        # print(direccion)
        direcciones.append(direccion)
        telephone = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputTextCelular"]')
        celular = telephone.get_attribute('value')
        # print(celular)
        celulares.append(celular)
        telephoneTwo = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputTextCelular2"]')
        celular_2 = telephoneTwo.get_attribute('value')
        # print(celular_2)
        celulares2.append(celular_2)
        email = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputTextEmail"]')
        correo = email.get_attribute('value')
        # print(correo)
        correos.append(correo)
        emailTwo = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputTextEmail2"]')
        correo_2 = emailTwo.get_attribute('value')
        # print(correo_2)
        correos2.append(correo_2)
    def scrapVacante():
        idVacante = driver.find_element(By.XPATH, '//*[@id="accordion:idInputTextIdVacante"]')
        vacante = idVacante.get_attribute('value')
        # print(vacante)
        vacantes.append(vacante)

        Area = driver.find_element(By.XPATH, '//*[@id="accordion:idInputTextNameTera"]')
        area = Area.get_attribute('value')
        # print(area)
        areas.append(area)

        municip = driver.find_element(By.XPATH, '//*[@id="accordion:paramMun"]')
        municipio = municip.get_attribute('value')
        # print(municipio)
        municipios.append(municipio)

        school = driver.find_element(By.XPATH, '//*[@id="accordion:idInputTextName"]')
        Establecimiento = school.get_attribute('value')
        # print(Establecimiento)
        establecimientos.append(Establecimiento)

        site = driver.find_element(By.XPATH, '//*[@id="accordion:paramZona"]')
        sede = site.get_attribute('value')
        # print(sede)
        sedes.append(sede)
    def scrapPuntaje():
        point1 = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewValores:tblCandidatos_data"]/tr[1]/td[7]')
        puntaje = point1.text
        # print(puntaje)
        puntajes.append(puntaje)

        try:
            point2 = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewValores:tblCandidatos_data"]/tr[2]/td[7]')
            puntaje = point2.text
            # print(puntaje)
            puntajes.append(puntaje)
        except selenium.common.exceptions.NoSuchElementException:
            puntajes.append(0)

        try:
            # si la vacante tiene solo dos preselccionados poner en comillas el siguiente codigo:
            point3 = driver.find_element(By.XPATH, '//*[@id="accordion:tabViewValores:tblCandidatos_data"]/tr[3]/td[7]')
            puntaje = point3.text
            # print(puntaje)
            puntajes.append(puntaje)
        except selenium.common.exceptions.NoSuchElementException:
            puntajes.append(0)


    def scrapAllPostulados():
        scrapVacante()

        # SCRAP PUNTAJE
        scrapPuntaje()

        postuladoUno_Button = driver.find_element(By.ID, 'accordion:tabViewValores:tblCandidatos:0:j_idt199')
        postuladoUno_Button.click()
        sleep(3)
        driver.switch_to.window(driver.window_handles[1])

        # SCRAP_POSTULADOS
        scrapPostulado()

        driver.close()

        driver.switch_to.window(driver.window_handles[0])

        # SCRAP_VACANTE
        scrapVacante()

        try:
            postuladoDos_Button = driver.find_element(By.ID, 'accordion:tabViewValores:tblCandidatos:1:j_idt199')
            postuladoDos_Button.click()
            sleep(3)
            driver.switch_to.window(driver.window_handles[1])

            sleep(3)

            scrapPostulado()

            driver.close()
            driver.switch_to.window(driver.window_handles[0])
        except selenium.common.exceptions.NoSuchElementException:
            cedula = 0
            cedulas.append(cedula)
            nombre = "na"
            nombres.append(nombre)
            apellido = "na"
            print(nombre + " " + apellido)
            apellidos.append(apellido)
            lugar_Nacimiento = "na"
            nacimientos.append(lugar_Nacimiento)
            lugar_Residencia = "na"
            residencias.append(lugar_Residencia)
            direccion = "na"
            direcciones.append(direccion)
            celular = 0
            celulares.append(celular)
            celular_2 = 0
            celulares2.append(celular_2)
            correo = "na"
            correos.append(correo)
            correo_2 = "na"
            correos2.append(correo_2)

        scrapVacante()

        # si la vacante tiene solo dos preselccionados poner en comillas el siguiente codigo:
        try:
            postuladoTres_Button = driver.find_element(By.ID, 'accordion:tabViewValores:tblCandidatos:2:j_idt199')
            postuladoTres_Button.click()
            sleep(3)
            driver.switch_to.window(driver.window_handles[1])

            sleep(2)
            scrapPostulado()

            driver.close()
            driver.switch_to.window(driver.window_handles[0])
        except selenium.common.exceptions.NoSuchElementException:
            cedula = 0
            cedulas.append(cedula)
            nombre = "na"
            nombres.append(nombre)
            apellido = "na"
            print(nombre + " " + apellido)
            apellidos.append(apellido)
            lugar_Nacimiento = "na"
            nacimientos.append(lugar_Nacimiento)
            lugar_Residencia = "na"
            residencias.append(lugar_Residencia)
            direccion = "na"
            direcciones.append(direccion)
            celular = 0
            celulares.append(celular)
            celular_2 = 0
            celulares2.append(celular_2)
            correo = "na"
            correos.append(correo)
            correo_2 = "na"
            correos2.append(correo_2)


    def exportData():
        df = pd.DataFrame()
        df.insert(0, 'ID_VACANTE', vacantes, allow_duplicates=False)
        df.insert(1, 'AREA', areas, allow_duplicates=False)
        df.insert(2, 'MUNICIPIO', municipios, allow_duplicates=False)
        df.insert(3, 'Establecimiento', establecimientos, allow_duplicates=False)
        df.insert(4, 'Sede', sedes, allow_duplicates=False)
        df.insert(5, 'Identificacion', cedulas, allow_duplicates=False)
        df.insert(6, 'Nombre', nombres, allow_duplicates=False)
        df.insert(7, 'Apellido', apellidos, allow_duplicates=False)
        df.insert(8, 'Puntaje', puntajes, allow_duplicates=False)
        df.insert(9, 'Lugar_Nacimiento', nacimientos, allow_duplicates=False)
        df.insert(10, 'Lugar_Residencia', residencias, allow_duplicates=False)
        df.insert(11, 'Direccion', direcciones, allow_duplicates=False)
        df.insert(12, 'Celular', celulares, allow_duplicates=False)
        df.insert(13, 'Celular2', celulares2, allow_duplicates=False)
        df.insert(14, 'Correo_Electronico', correos, allow_duplicates=False)
        df.insert(15, 'Correo_Electronico2', correos2, allow_duplicates=False)
        df.insert(16, 'space', " ", allow_duplicates=False)

        fullName = df.Nombre + df.space + df.Apellido
        df.insert(6, 'Nombre_completo', fullName, allow_duplicates=False)
        del df['Nombre']
        del df['Apellido']
        del df['space']

        df.head(5)
        ficheroActual = os.getcwd()
        df.to_excel(ficheroActual + '/resultado.xlsx', index=False)

        # IR A LA PAGINA DE LA VACANTE

    areaInput = input("Escriba el área de las vacantes: ")
    print(areaInput)

    def inputAreaCodigo():

        input_area = WebDriverWait(driver, 4).until(
            EC.presence_of_element_located(
                (By.XPATH, '//*[@id="accordion:resultados:tblVacantesAgrup:j_idt75:filter"]')))
        input_area.send_keys(areaInput)
        sleep(2)

        areaSelect_button = driver.find_element(By.XPATH, '//*[@id="accordion:resultados:tblVacantesAgrup_data"]')
        areaSelect_button.click()
        sleep(6)


    inputAreaCodigo()

    def scrapperArea():
        from bs4 import BeautifulSoup
        body = driver.execute_script("return document.body")
        source = body.get_attribute('innerHTML')
        soup = BeautifulSoup(source, 'html.parser')
        sizer = soup.find('tbody', id="accordion:resultados:tblVacantesAgrup_data")
        sizerScrap = []

        for td in sizer.find_all('tr'):
            row = [i.text for i in td.find_all('td')]
            sizerScrap.append(row)

        import pandas as pd
        sizerAll = pd.DataFrame(sizerScrap)
        columns = ['DPTO', 'AREA', 'VACANTESABIERTAS', 'TOTALCAUCA']
        sizerAll.columns = columns
        areaSize = []
        areaSize = sizerAll['VACANTESABIERTAS']
        print("se recogeran datos de " + areaSize + " vacantes en estado abierta")

        input_estate = WebDriverWait(driver, 4).until(
            EC.presence_of_element_located((By.XPATH, '//*[@id="accordion:resultados:tblVacantes:j_idt128:filter"]')))
        input_estate.send_keys("AB")

        loopSize = int(areaSize[0])

        # if loopSize == 0:
        # listSize = 0

        # listaTamano = list(range(loopSize))
        # listSize = len(listaTamano)

        home_button = driver.find_element(By.XPATH, '//*[@id="closeSesison:j_idt37"]')
        home_button.click()
        sleep(3)

        mainURL = '//*[@id="accordion:resultados:tblVacantes_data"]/tr['
        Page = 1
        if loopSize > 0:

            for n in range(loopSize):
                # n=n+9

                input_area = WebDriverWait(driver, 4).until(EC.presence_of_element_located(
                    (By.XPATH, '//*[@id="accordion:resultados:tblVacantesAgrup:j_idt75:filter"]')))
                input_area.send_keys(areaInput)
                sleep(2)

                areaSelect_button = driver.find_element(By.XPATH,
                                                        '//*[@id="accordion:resultados:tblVacantesAgrup_data"]')
                areaSelect_button.click()
                sleep(4)

                input_estate = WebDriverWait(driver, 4).until(
                    EC.presence_of_element_located(
                        (By.XPATH, '//*[@id="accordion:resultados:tblVacantes:j_idt128:filter"]')))
                input_estate.send_keys("AB")
                sleep(4)

                # selecciono el área en la que estamos trabajando

                # i=n+1

                if n > 9 and n < 20:  # nuevo cambio: condicional para pasar a la página 2 y revisar las vacantes  //*[@id="accordion:resultados:tblVacantes_paginator_top"]/span/a[2]
                    page2_button = driver.find_element(By.XPATH,
                                                       '//*[@id="accordion:resultados:tblVacantes_paginator_top"]/span/a[2]')
                    page2_button.click()
                    # i = i-10
                    # i = str(i)
                    n = n - 10
                    sleep(2)

                if n > 19 and n < 30:
                    page3_button = driver.find_element(By.XPATH, '//*[@id="accordion:resultados:tblVacantes_paginator_top"]/span/a[3]')
                    page3_button.click()
                    # i = i-10
                    # i = str(i)
                    n = n - 20
                    sleep(2)

                if n > 29:
                    page4_button = driver.find_element(By.XPATH, '//*[@id="accordion:resultados:tblVacantes_paginator_top"]/span/a[4]')
                    page4_button.click()
                    # i = i-10
                    # i = str(i)
                    n = n - 30
                    sleep(2)


                i = str(n + 1)

                vacante_Button = driver.find_element(By.XPATH, mainURL + i + "]")
                vacante_Button.click()
                sleep(4)

                # scraping de la vacante

                scrapPuntaje()
                scrapVacante()

                postuladoUno_Button = driver.find_element(By.ID, 'accordion:tabViewValores:tblCandidatos:0:j_idt199')
                postuladoUno_Button.click()
                sleep(3)

                driver.switch_to.window(driver.window_handles[1])

                # tomar la información que se necesita para recopilar los datos de los postulados

                scrapPostulado()
                driver.close()

                driver.switch_to.window(driver.window_handles[0])

                scrapVacante()

                postuladoDos_Button = driver.find_element(By.ID, 'accordion:tabViewValores:tblCandidatos:1:j_idt199')
                postuladoDos_Button.click()
                sleep(3)
                driver.switch_to.window(driver.window_handles[1])

                sleep(3)

                # tomar la información que se necesita para recopilar los datos de los postulados
                scrapPostulado()
                driver.close()

                driver.switch_to.window(driver.window_handles[0])

                scrapVacante()

                postuladoTres_Button = driver.find_element(By.ID, 'accordion:tabViewValores:tblCandidatos:2:j_idt199')
                postuladoTres_Button.click()
                sleep(3)
                driver.switch_to.window(driver.window_handles[1])

                sleep(3)

                # tomar la información que se necesita para recopilar los datos de los postulados
                scrapPostulado()
                driver.close()

                driver.switch_to.window(driver.window_handles[0])

                home_button = driver.find_element(By.XPATH, '//*[@id="closeSesison:j_idt37"]')
                home_button.click()
                sleep(3)

    scrapperArea()

    home_button = driver.find_element(By.XPATH, '//*[@id="closeSesison:j_idt37"]')
    home_button.click()
    sleep(3)

    moreData = input("Desea recoger todos los datos de vacantes abiertas de otra area? si/no:  ")

    while moreData == "si":
        areaInput = input("Escriba el área de las vacantes: ")
        print(areaInput)
        inputAreaCodigo()
        scrapperArea()
        sleep(3)
        moreData = input("Desea recoger datos de otra vacante? si/no:  ")

loginSisma()

def scrapProcess():
    print('mediante este programa, usted puede realizar:')
    print('a. Recolectar datos de TODAS las vacantes abiertas en TODAS las áreas')
    print('b. Recolectar datos de TODAS las vacantes abiertas en Una sola o varias áreas')
    print('c. Recolectar datos de una vacante específica con el ID de la vacante')
    print('d. Recolectar datos de vacantes relacionadas en un cuadro excel')
    process = input("escriba el tipo de recolección de datos que va a realizar:  (a / b / c / d ) :  ").lower()

    if process == "c":
        RecogerUnaVacante()

    if process == "b":
        RecogerUnArea()

    if process == "a":
        RecogerTodo()

    if process == "d":
        RecogerVacanteslistado()

try:
    scrapProcess()

    moreScrapper = input("Desea recoger más datos? si/no:  ").lower()

    while moreScrapper == "si":
        scrapProcess()
        home_button = driver.find_element(By.XPATH, '//*[@id="closeSesison:j_idt37"]')
        home_button.click()
        sleep(3)
        moreScrapper = input("Desea recoger más datos? si/no:  ").lower()
        moreScrapper.lower()

except selenium.common.exceptions.NoSuchElementException:
    print("No se pudo ubicar un elemento en la última vacante, \npor lo cual se recogen las vacantes hasta este punto")
    # aqui agregar valores a todas las listas para saltar el proximo error
    puntajes.append("---")
    cedulas.append("---")
    nombres.append("---")
    apellidos.append("---")
    nacimientos.append("---")
    residencias.append("---")
    direcciones.append("---")
    celulares.append("---")
    celulares2.append("---")
    correos.append("---")
    correos2.append("---")


df = pd.DataFrame()

try:
    """df.insert(0, 'ID_VACANTE', vacantes, allow_duplicates=False)
    df.insert(1, 'AREA', areas, allow_duplicates=False)
    df.insert(2, 'MUNICIPIO', municipios, allow_duplicates=False)
    df.insert(3, 'Establecimiento', establecimientos, allow_duplicates=False)
    df.insert(4, 'Sede', sedes, allow_duplicates=False)
    df.insert(5, 'Identificacion', cedulas, allow_duplicates=False)
    df.insert(6, 'Nombre', nombres, allow_duplicates=False)
    df.insert(7, 'Apellido', apellidos, allow_duplicates=False)
    df.insert(8, 'Puntaje', puntajes, allow_duplicates=False)
    df.insert(9, 'Lugar_Nacimiento', nacimientos, allow_duplicates=False)
    df.insert(10, 'Lugar_Residencia', residencias, allow_duplicates=False)
    df.insert(11, 'Direccion', direcciones, allow_duplicates=False)
    df.insert(12, 'Celular', celulares, allow_duplicates=False)
    df.insert(13, 'Celular2', celulares2, allow_duplicates=False)
    df.insert(14, 'Correo_Electronico', correos, allow_duplicates=False)
    df.insert(15, 'Correo_Electronico2', correos2, allow_duplicates=False)
    df.insert(16, 'space', " ", allow_duplicates=False)"""

    df['ID_VACANTE'] = vacantes
    df['AREA'] = areas
    df['MUNICIPIO'] = municipios
    df['Establecimiento'] = establecimientos
    df['Sede'] = sedes
    df['Identificacion'] = cedulas
    df['Nombre'] = nombres
    df['Apellido'] = apellidos
    df['Puntaje'] = puntajes
    df['Lugar_Nacimiento'] = nacimientos
    df['Lugar_Residencia'] = residencias
    df['Direccion'] = direcciones
    df['Celular'] = celulares
    df['Celular2'] = celulares2
    df['Correo_Electronico'] = correos
    df['Correo_Electronico2'] = correos2
    df.insert(16, 'space', " ", allow_duplicates=False)

    fullName = df.Nombre + df.space + df.Apellido
    df.insert(6, 'Nombre_completo', fullName, allow_duplicates=False)
    del df['Nombre']
    del df['Apellido']
    del df['space']

    df['AREA'] = df['AREA'].str.upper()
    df['MUNICIPIO'] = df['MUNICIPIO'].str.upper()
    df['Nombre_completo'] = df['Nombre_completo'].str.upper()

except ValueError:
    print("los valores a ingresar no coinciden con el indice, \ncontinuamos exportando el archivo excel")


df.head(5)
ficheroActual = os.getcwd()

df.to_excel(ficheroActual+'/resultado.xlsx', index=False)

print("Los datos se han recopilado con éxito, Atentamente Luis K Muñoz")


