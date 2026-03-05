from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

try:
    # Открываем страницу
    link = "http://suninjuly.github.io/find_link_text"
    browser = webdriver.Chrome()
    browser.get(link)
    
    # Вычисляем зашифрованный текст ссылки
    encrypted_text = str(math.ceil(math.pow(math.pi, math.e)*10000))
    
    # Находим ссылку по тексту и кликаем по ней
    link_element = browser.find_element(By.LINK_TEXT, encrypted_text)
    link_element.click()
    
    # Заполняем форму регистрации
    input1 = browser.find_element(By.TAG_NAME, "input")
    input1.send_keys("Ivan")
    input2 = browser.find_element(By.NAME, "last_name")  # ИСПРАВЛЕНО: last_name вместо first_name
    input2.send_keys("Petrov")
    input3 = browser.find_element(By.CLASS_NAME, "city")
    input3.send_keys("Smolensk")
    input4 = browser.find_element(By.ID, "country")
    input4.send_keys("Russia")
    
    # Нажимаем кнопку отправки
    button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    button.click()
    
    # Ждем появления результата
    time.sleep(30)
    
finally:
    # Закрываем браузер
    browser.quit()
