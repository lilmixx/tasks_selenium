from selenium import webdriver
from selenium.webdriver.common.by import By
import time

try:
    # Для проверки первой страницы (работает)
    # link = "http://suninjuly.github.io/registration1.html"
    
    # Для проверки второй страницы (падает с ошибкой)
    link = "http://suninjuly.github.io/registration2.html"
    
    browser = webdriver.Chrome()
    browser.get(link)

    # Заполняем обязательные поля
    # Используем уникальные селекторы: first, second, third
    input1 = browser.find_element(By.CSS_SELECTOR, ".first:required")
    input1.send_keys("Ivan")
    
    input2 = browser.find_element(By.CSS_SELECTOR, ".second:required")
    input2.send_keys("Petrov")
    
    input3 = browser.find_element(By.CSS_SELECTOR, ".third:required")
    input3.send_keys("test@example.com")

    # Отправляем форму
    button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    button.click()

    # Ждем загрузки страницы
    time.sleep(1)

    # Находим элемент с текстом приветствия
    welcome_text_elt = browser.find_element(By.TAG_NAME, "h1")
    welcome_text = welcome_text_elt.text

    # Проверяем, что ожидаемый текст совпадает с текстом на странице
    assert "Congratulations! You have successfully registered!" == welcome_text

finally:
    # Закрываем браузер
    time.sleep(5)
    browser.quit()
    