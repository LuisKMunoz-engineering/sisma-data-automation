from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import sleep
import os
from dotenv import load_dotenv

from pathlib import Path

env_path = Path(__file__).resolve().parents[2] / "config/.env"
load_dotenv(env_path)

SISMA_USER = os.getenv("SISMA_USER")
SISMA_PASSWORD = os.getenv("SISMA_PASSWORD")

def login_sisma(driver):
    driver.get('https://sistemamaestro.mineducacion.gov.co/SistemaMaestro/login.xhtml')

    input_user = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, '//*[@id="formlogin:j_idt64:inputLogin"]'))
    )
    input_user.send_keys(SISMA_USER)
    sleep(0.5)
    input_pass = driver.find_element(By.XPATH, '//*[@id="formlogin:j_idt64:inputPassword"]')
    input_pass.send_keys(SISMA_PASSWORD)
    sleep(0.5)
    login_button = driver.find_element(By.XPATH, '//*[@id="formlogin:j_idt64:butLoggear"]/span[2]')
    login_button.click()

    sleep(5)

    input_user = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, '//*[@id="formlogin:j_idt64:inputLogin"]'))
    )
    input_user.send_keys(SISMA_USER)
    sleep(0.5)
    input_pass = driver.find_element(By.XPATH, '//*[@id="formlogin:j_idt64:inputPassword"]')
    input_pass.send_keys(SISMA_PASSWORD)
    sleep(0.5)
    login_button = driver.find_element(By.XPATH, '//*[@id="formlogin:j_idt64:butLoggear"]/span[2]')
    login_button.click()
    sleep(3)