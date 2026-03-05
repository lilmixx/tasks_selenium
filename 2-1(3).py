from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

try:
    # Открываем страницу (можно заменить на selects2.html для проверки)
    link = "https://suninjuly.github.io/selects1.html"
    browser = webdriver.Chrome()
    browser.get(link)

    # 1. Находим элементы с числами и получаем их текст
    num1_element = browser.find_element(By.CSS_SELECTOR, "span#num1")
    num2_element = browser.find_element(By.CSS_SELECTOR, "span#num2")
    
    # 2. Преобразуем текст в целые числа и считаем сумму
    num1 = int(num1_element.text)
    num2 = int(num2_element.text)
    result_sum = num1 + num2
    print(f"Нашли числа: {num1} и {num2}, сумма = {result_sum}")

    # 3. Работаем с выпадающим списком
    # Находим сам элемент select
    select_element = browser.find_element(By.CSS_SELECTOR, "select#dropdown")
    # Создаем объект Select для удобной работы
    select = Select(select_element)
    
    # 4. Выбираем option с нужным значением
    # Важно: передаем сумму как строку!
    select.select_by_value(str(result_sum))
    
    # 5. Нажимаем кнопку Submit
    button = browser.find_element(By.CSS_SELECTOR, "button[type='submit']")
    button.click()

    # Ждем загрузки страницы с результатом
    time.sleep(5)

finally:
    # Даем время скопировать код и закрываем браузер
    time.sleep(10)
    browser.quit()