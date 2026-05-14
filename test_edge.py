from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

time.sleep(2)

driver = webdriver.Edge()
wait = WebDriverWait(driver, 10)

driver.get("https://the-internet.herokuapp.com/login")
time.sleep(2)

username = wait.until(EC.presence_of_element_located((By.ID, "username")))
password = driver.find_element(By.ID, "password")
time.sleep(2)

username.send_keys("tomsmith")
time.sleep(2)

password.send_keys("SuperSecretPassword!")
time.sleep(2)

driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
time.sleep(2)

message = wait.until(
    EC.presence_of_element_located((By.ID, "flash"))
)

assert "You logged into a secure area!" in message.text
time.sleep(2)

driver.quit()
time.sleep(2)