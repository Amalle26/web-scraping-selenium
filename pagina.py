from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.edge.options import Options as EdgeOptions
import time


options = EdgeOptions()
# options.add_argument("--headless")  # opcional: roda sem abrir janela
service = EdgeService("msedgedriver.exe")

driver = webdriver.Edge(
    service=service,
    options=options
)

try:
    driver.get("https://quotes.toscrape.com/")
    time.sleep(2)

    quotes = driver.find_elements(By.CLASS_NAME, "text")
    authors = driver.find_elements(By.CLASS_NAME, "author")

    for quote, author in zip(quotes, authors):
        print(f"{author.text} → {quote.text}")

finally:
    driver.quit()
