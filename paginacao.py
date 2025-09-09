from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.edge.options import Options as EdgeOptions
import pandas as pd
import time


options = EdgeOptions()
# options.add_argument("--headless")  # roda sem abrir janela
service = EdgeService("msedgedriver.exe")  # ajuste o caminho se necessário

driver = webdriver.Edge(service=service, options=options)

# Lista para armazenar os resultados
dados = []

try:
    driver.get("https://quotes.toscrape.com/")
    time.sleep(2)

    while True:
        # 1. Pegar citações e autores da página atual
        quotes = driver.find_elements(By.CLASS_NAME, "text")
        authors = driver.find_elements(By.CLASS_NAME, "author")

        for quote, author in zip(quotes, authors):
            dados.append({"Autor": author.text, "Citação": quote.text})

        # 2. Verificar se existe botão "Next"
        try:
            next_button = driver.find_element(By.LINK_TEXT, "Next →")
            next_button.click()
            time.sleep(2)
        except:
            # Se não achar o botão, acabou a paginação
            break

finally:
    driver.quit()


# Salvando resultados

# TXT
with open("quotes.txt", "w", encoding="utf-8") as f:
    for item in dados:
        f.write(f"{item['Autor']} → {item['Citação']}\n")

# Excel
df = pd.DataFrame(dados)
df.to_excel("quotes.xlsx", index=False)

print("Raspagem concluída! Arquivos 'quotes.txt' e 'quotes.xlsx' foram salvos.")
