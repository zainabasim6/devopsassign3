from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def test_homepage():
    options = Options()
    options.add_argument("--headless")
    driver = webdriver.Chrome(options=options)
    driver.get("http://localhost:5000")
    assert "Hello" in driver.page_source
    driver.quit()
