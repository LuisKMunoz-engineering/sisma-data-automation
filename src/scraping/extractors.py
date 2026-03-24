from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import sleep

def extract_vacante_data(driver):
    """Extrae información general de la vacante"""

    vacante = {
        "id_vacante": driver.find_element(By.XPATH, '//*[@id="accordion:idInputTextIdVacante"]').get_attribute('value'),
        "area": driver.find_element(By.XPATH, '//*[@id="accordion:idInputTextNameTera"]').get_attribute('value'),
        "municipio": driver.find_element(By.XPATH, '//*[@id="accordion:paramMun"]').get_attribute('value'),
        "establecimiento": driver.find_element(By.XPATH, '//*[@id="accordion:idInputTextName"]').get_attribute('value'),
        "sede": driver.find_element(By.XPATH, '//*[@id="accordion:paramZona"]').get_attribute('value'),
    }
    return vacante

def extract_puntajes(driver):
    """Extrae puntajes de los candidatos"""

    puntajes = []

    filas = driver.find_elements(By.XPATH, '//*[@id="accordion:tabViewValores:tblCandidatos_data"]/tr')

    for fila in filas[:3]:  # máximo 3 candidatos
        try:
            puntaje = fila.find_element(By.XPATH, './td[7]').text
            puntajes.append(puntaje)
        except:
            puntajes.append("0")

    return puntajes


def extract_postulado_data(driver):
    """Extrae datos de un postulado (ventana nueva)"""

    return {
        "cedula": driver.find_element(By.XPATH, '//*[@id="accordion:acordBasic:idInputTextNroDocument"]').get_attribute('value'),
        "nombre": driver.find_element(By.XPATH, '//*[@id="accordion:acordBasic:idInputTextName"]').get_attribute('value'),
        "apellido": driver.find_element(By.XPATH, '//*[@id="accordion:acordBasic:idInputTextFirstLastNam"]').get_attribute('value'),
        "lugar_nacimiento": driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputCiudadNacimiento_label"]').text,
        "lugar_residencia": driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputCiudad_label"]').text,
        "direccion": driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputTextDireccion"]').get_attribute('value'),
        "celular": driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputTextCelular"]').get_attribute('value'),
        "celular2": driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputTextCelular2"]').get_attribute('value'),
        "correo": driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputTextEmail"]').get_attribute('value'),
        "correo2": driver.find_element(By.XPATH, '//*[@id="accordion:tabViewGenral:idInputTextEmail2"]').get_attribute('value'),
    }


def extract_postulados(driver):
    """Extrae todos los postulados desde la tabla"""

    postulados = []

    filas = driver.find_elements(By.XPATH, '//*[@id="accordion:tabViewValores:tblCandidatos_data"]/tr')

    for i in range(min(3, len(filas))):

        # 🔴 RECONSULTAR elementos (evita stale)
        filas = driver.find_elements(By.XPATH, '//*[@id="accordion:tabViewValores:tblCandidatos_data"]/tr')
        
        try:
            ##boton = filas[i].find_element(By.XPATH, './/a')
            #boton.click()

            postulado_Button = driver.find_element(By.ID, f'accordion:tabViewValores:tblCandidatos:{i}:j_idt199')
            postulado_Button.click()
            sleep(3)
            driver.switch_to.window(driver.window_handles[1])
           

            data = extract_postulado_data(driver)
            postulados.append(data)

            driver.close()
            driver.switch_to.window(driver.window_handles[0])
            sleep(3)

        except Exception as e:
            postulados.append({"na": str(e)})

    return postulados