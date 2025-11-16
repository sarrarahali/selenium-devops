from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.by import By
import time

def test_google_search():
    options = Options()
    options.add_argument("--headless")  # exécuter sans interface graphique

    # Utiliser Service pour GeckoDriver
    service = Service("/usr/local/bin/geckodriver")

    driver = webdriver.Firefox(service=service, options=options)

    driver.get("https://www.google.com")
    print("Titre réel de la page :", driver.title)

    search = driver.find_element(By.NAME, "q")
    search.send_keys("Sarra Rahali Selenium Test")
    search.submit()

    time.sleep(2)  # attendre que la page charge le nouveau titre
    print("Titre après recherche :", driver.title)

    driver.quit()
    print("Test Selenium terminé 🎉")

if __name__ == "__main__":
    test_google_search()

