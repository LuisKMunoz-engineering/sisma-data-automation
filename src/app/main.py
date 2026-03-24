from src.scraping.driver import get_driver
from src.scraping.login import login_sisma
from src.scraping.extractors import extract_vacante_data
from src.scraping.scraper import SismaScraper
from src.output.export import export_to_excel
from src.scraping.navigation import go_to_vacante
from src.output.export import export_to_excel

def main():

    driver = get_driver()

    login_sisma(driver)

    go_to_vacante(driver)

    extract_vacante_data(driver)

    scraper = SismaScraper(driver)
    data = scraper.scrape_vacante()

    #print(data) #prueba para visualizar resultado antes de exportar

    export_to_excel(data)

    driver.quit()


if __name__ == "__main__":
    main()