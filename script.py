# Minha primeira automação



from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

import time
import os

# credencias
email = os.getenv("LOGIN_EMAIL_VD")
senha = os.getenv("LOGIN_SENHA_VD")



# Configuração do navegador
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

# Acessa o site
driver.get("https://hub.visualdoxa.com/")

time.sleep(2)  

#aqui eu vou fazer ele puxar os elementos

acessar_login = driver.find_element(By.LINK_TEXT,"Já tenho conta")
acessar_login.click()

time.sleep(2)


email_login = driver.find_element(By.ID,"email")
email_login.send_keys(email)

time.sleep(2)

senha_login = driver.find_element(By.ID,"password")
senha_login.send_keys(senha)

time.sleep(2)

botao_entrar = driver.find_element(By.XPATH,"//button[normalize-space()='Entrar']")
botao_entrar.click()

time.sleep(10)  # Esperar a pagina pra ver se aparece algum erro