# tests/selenium_tests.py
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class TestFlaskApp:
    
    @pytest.fixture(scope="class")
    def driver(self):
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_argument('--headless')
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        
        driver = webdriver.Chrome(options=chrome_options)
        driver.implicitly_wait(10)
        yield driver
        driver.quit()
    
    def test_home_page(self, driver):
        """Test 1: Home page loads"""
        driver.get("http://flask:5000")
        assert "Flask" in driver.title or "Flask" in driver.page_source
        print("✓ Test 1: Home page loads correctly")
    
    def test_login_page(self, driver):
        """Test 2: Login page accessible"""
        driver.get("http://flask:5000/login")
        assert driver.find_element(By.TAG_NAME, "form")
        print("✓ Test 2: Login page accessible")
