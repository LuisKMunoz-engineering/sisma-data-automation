import selenium
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from src.processing.models import Vacante
from time import sleep

def go_to_vacante(driver):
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