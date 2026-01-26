# Minha primeira automação



from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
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

#Config para a localização dos inputs
driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

wait = WebDriverWait(driver, 10)


# Acessa o site
driver.get("https://hub.visualdoxa.com/") 

Acesso_Input = wait.until(
        EC.presence_of_element_located((By.LINK_TEXT,"Já tenho conta"))
    )

#aqui eu vou fazer ele puxar os elementos

Acesso_Input
acessar_login = driver.find_element(By.LINK_TEXT,"Já tenho conta")
acessar_login.click()

Email_Input = wait.until(
        EC.presence_of_element_located((By.ID, "email"))
    )


Email_Input
email_login = driver.find_element(By.ID,"email")
email_login.send_keys(email)


senha_login = driver.find_element(By.ID,"password")
senha_login.send_keys(senha)

Entrar_Input = wait.until(
        EC.presence_of_element_located((By.XPATH,"//button[normalize-space()='Entrar']"))
    )

botao_entrar = driver.find_element(By.XPATH,"//button[normalize-space()='Entrar']")
botao_entrar.click()


time.sleep(5)  

driver.quit()
