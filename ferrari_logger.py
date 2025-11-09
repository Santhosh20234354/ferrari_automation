import logging
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

logging.basicConfig(
    filename="ferrari_automation.log",
    filemode="a",
    format="%(asctime)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
wait = WebDriverWait(driver, 15)
driver.maximize_window()
driver.get("https://www.ferrari.com/en-EN")

try:
    wait.until(EC.element_to_be_clickable((By.ID, "onetrust-accept-btn-handler"))).click()
    logging.info(" Cookies accepted")
except Exception as e:
    logging.warning(" No cookie banner - {e}")

try:
    search_link = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//a[@href='/en-EN/search' and normalize-space()='Search']")
        )
    )
    search_link.click()
    logging.info(" Clicked on Search link")
except Exception as e:
    logging.error(" Could not click on 'Search': {e}")

try:
    wait.until(EC.presence_of_element_located((By.ID, "search-input"))).send_keys("laferrari")
    logging.info(" Entered search term: laferrari")  
except Exception as e:
    logging.error(" Could not enter search term: {e}")

time.sleep(5)
driver.quit()
logging.info(" Browser closed successfully")
