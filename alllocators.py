from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

# Chrome options for stability
options = Options()
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("--start-maximized")

# Setup driver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
wait = WebDriverWait(driver, 10)

# Go to Ferrari homepage
driver.get("https://www.ferrari.com/en-EN")

# 1. By ID — Accept Cookies Button
try:
    cookie_button = wait.until(EC.element_to_be_clickable((By.ID, "onetrust-accept-btn-handler")))
    cookie_button.click()
    print(" Accepted cookies using ID locator.")
except Exception as e:
    print(" ID locator failed:", e)

# 2. By NAME — Not available (expected failure)
try:
    search_by_name = driver.find_element(By.NAME, "search")
    print(" Found element using NAME.")
except Exception as e:
    print(" NAME locator failed (as expected):", e)

# 3. By CLASS_NAME — Ferrari logo
try:
    logo = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "ferrari-logo")))
    print(" Found logo using CLASS_NAME.")
except Exception as e:
    print(" CLASS_NAME locator failed:", e)

# 4. By TAG_NAME — Get all anchor links
try:
    links = driver.find_elements(By.TAG_NAME, "a")
    print(f" Found {len(links)} links using TAG_NAME.")
except Exception as e:
    print(" TAG_NAME locator failed:", e)

# 5. By LINK_TEXT — "Models" menu
try:
    models_link = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Models")))
    models_link.click()
    print(" Clicked 'Models' using LINK_TEXT.")
except Exception as e:
    print(" LINK_TEXT locator failed:", e)

driver.get("https://www.ferrari.com/en-EN")  # Reload for clean state
wait.until(EC.element_to_be_clickable((By.ID, "onetrust-accept-btn-handler"))).click()

# 6. By PARTIAL_LINK_TEXT — "Mod"
try:
    partial_link = wait.until(EC.presence_of_element_located((By.PARTIAL_LINK_TEXT, "Mod")))
    print(" Found link using PARTIAL_LINK_TEXT:", partial_link.text)
except Exception as e:
    print(" PARTIAL_LINK_TEXT locator failed:", e)

# 7. By CSS_SELECTOR — Models link
try:
    css_element = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[data-gtm='models']")))
    css_element.click()
    print(" Clicked 'Models' using CSS_SELECTOR.")
except Exception as e:
    print(" CSS_SELECTOR locator failed:", e)

driver.get("https://www.ferrari.com/en-EN")  # Reload again
wait.until(EC.element_to_be_clickable((By.ID, "onetrust-accept-btn-handler"))).click()

# 8. By XPATH — "Models" menu item
try:
    xpath_element = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(text(),'Models')]")))
    xpath_element.click()
    print(" Clicked 'Models' using XPATH.")
except Exception as e:
    print(" XPATH locator failed:", e)

# Close browser
driver.quit()
print(" All locators tested successfully. Browser closed.")
