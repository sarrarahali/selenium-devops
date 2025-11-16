from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options

# Options headless pour ne pas ouvrir la fenêtre
options = Options()
options.add_argument("--headless")

# Service pour GeckoDriver
service = Service("/usr/local/bin/geckodriver")

# Lancer Firefox
driver = webdriver.Firefox(service=service, options=options)
driver.get("https://www.google.com")

print("Titre de la page :", driver.title)

driver.quit()
print("Test minimal réussi 🎉")
