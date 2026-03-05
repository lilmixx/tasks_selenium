from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

# Функция для вычисления значения
def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))

try:
    # Открываем страницу
    link = "http://suninjuly.github.io/redirect_accept.html"
    browser = webdriver.Chrome()
    browser.get(link)

    # 1. Нажимаем на кнопку "I want to go on a magical journey!"
    button = browser.find_element(By.CSS_SELECTOR, "button[type='submit']")
    button.click()

    # 2. Переключаемся на новую вкладку
    # Запоминаем имя текущей вкладки (она сейчас не нужна)
    first_window = browser.window_handles[0]
    # Получаем имя новой вкладки
    new_window = browser.window_handles[1]
    # Переключаемся на новую вкладку
    browser.switch_to.window(new_window)
    
    print(f"Переключились на новую вкладку: {new_window}")

    # 3. На новой странице решаем капчу для робота
    # Считываем значение x
    x_element = browser.find_element(By.CSS_SELECTOR, "span#input_value")
    x = x_element.text
    print(f"Найденное значение x: {x}")

    # Вычисляем значение функции
    y = calc(x)
    print(f"Вычисленный ответ: {y}")

    # Вводим ответ в текстовое поле
    input_field = browser.find_element(By.CSS_SELECTOR, "input#answer")
    input_field.send_keys(y)

    # Нажимаем кнопку Submit
    submit_button = browser.find_element(By.CSS_SELECTOR, "button[type='submit']")
    submit_button.click()

    # Ждем загрузки страницы с результатом
    time.sleep(5)

finally:
    # Даем время скопировать код
    time.sleep(10)
    # Закрываем браузер
    browser.quit()
    