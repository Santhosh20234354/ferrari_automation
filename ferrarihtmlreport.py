import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

@pytest.fixture
def driver():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    yield driver
    driver.quit()

def test_search_laferrari(driver):
    driver.get("https://www.ferrari.com/en-EN")
    wait = WebDriverWait(driver, 15)

    try:
        wait.until(EC.element_to_be_clickable((By.ID, "onetrust-accept-btn-handler"))).click()
        time.sleep(2)
    except:
        pass

    try:
        search_link = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@href='/en-EN/search' and normalize-space()='Search']")))
        search_link.click()
    except:
        pytest.fail("Search link not found")


    try:
        wait.until(EC.presence_of_element_located((By.ID, "search-input"))).send_keys("laferrari")
        time.sleep(2)
        assert "laferrari" in driver.page_source.lower()
    except Exception as e:
        pytest.fail(f"Search input failed: {str(e)}")
