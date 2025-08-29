import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


DOWNLOAD_DIR = os.path.dirname(os.path.abspath(__file__))  
print("Guardando en:", DOWNLOAD_DIR)

chrome_options = Options()
prefs = {
    "download.default_directory": DOWNLOAD_DIR, 
    "download.directory_upgrade": True,
    "safebrowsing.enabled": True
}
chrome_options.add_experimental_option("prefs", prefs)

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
try:
    driver.get("https://www.datos.gov.co/dataset/Requerimientos-Ciudadanos-16052024-al-16052025/j9e9-y4yi")

    time.sleep(5) 

    download_button = driver.find_element(By.XPATH, '//a[contains(@href,"download/requerimientosciudadonos")]')


    driver.execute_script("arguments[0].click();", download_button)

    print("Descarga iniciada...")
    time.sleep(10) 

    print(f" Dataset descargado en: {DOWNLOAD_DIR}")

finally:
    driver.quit()
