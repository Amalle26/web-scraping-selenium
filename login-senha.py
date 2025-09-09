from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.edge.options import Options as EdgeOptions
import time


options = EdgeOptions()
# options.add_argument("--headless")  # roda sem abrir janela (opcional)
service = EdgeService("msedgedriver.exe")

driver = webdriver.Edge(
    service=service,
    options=options
)

try:
    # 1. Abrir site de login
    driver.get("http://the-internet.herokuapp.com/login")
    time.sleep(2)

    # 2. Preencher usuário e senha
    usuario = driver.find_element(By.ID, "username")
    senha = driver.find_element(By.ID, "password")

    usuario.send_keys("tomsmith")
    senha.send_keys("SuperSecretPassword!")

    # 3. Enviar o formulário (ENTER)
    senha.send_keys(Keys.RETURN)

    # 4. Capturar mensagem de retorno
    time.sleep(2)
    mensagem = driver.find_element(By.ID, "flash").text
    print("Mensagem do sistema:", mensagem)

finally:
    driver.quit()
