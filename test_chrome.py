from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

def test_google_search():
    options = Options()
    # options.add_argument("--headless")  # pour test visuel, tu peux commenter
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    service = Service("/usr/bin/chromedriver")
    driver = webdriver.Chrome(service=service, options=options)

    driver.get("https://www.google.com")
    print("Title:", driver.title)
    assert "Google" in driver.title

    driver.quit()

if __name__ == "__main__":
    test_google_search()
