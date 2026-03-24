from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from src.scraping.extractors import (
    extract_vacante_data,
    extract_puntajes,
    extract_postulados
)


class SismaScraper:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def scrape_vacante(self):
        """
        Gestiona la extracción completa de una vacante:
        - datos generales
        - puntajes
        - postulados
        """

        # 🔹 Validar que estamos en la página correcta
        self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, '//*[@id="accordion:idInputTextIdVacante"]')
            )
        )

        vacante = extract_vacante_data(self.driver)
        puntajes = extract_puntajes(self.driver)
        postulados = extract_postulados(self.driver)

        return {
            "vacante": vacante,
            "puntajes": puntajes,
            "postulados": postulados
        }