from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import os


driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()


driver.get("https://www.ferrari.com/en-EN")


time.sleep(5)


try:
    cookie_button = driver.find_element(By.ID, "onetrust-accept-btn-handler")
    cookie_button.click()
    print(" Cookies accepted")
except:
    print(" No cookie banner")

folder_path = "screenshots"
os.makedirs(folder_path, exist_ok=True)

file_path = os.path.join(folder_path, "ferrari_homepage.png")
driver.save_screenshot(file_path)

print(f"📸 Screenshot saved at: {file_path}")


driver.quit()
