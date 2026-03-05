from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

# Функция для вычисления значения по условию
def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))

try:
    # Открываем страницу
    link = "https://suninjuly.github.io/math.html"
    browser = webdriver.Chrome()
    browser.get(link)

    # 1. Считываем значение x
    x_element = browser.find_element(By.CSS_SELECTOR, "span.nowrap[id='input_value']")
    x = x_element.text
    print(f"Найденное значение x: {x}")  # Для отладки

    # 2. Вычисляем значение функции
    y = calc(x)
    print(f"Вычисленный ответ y: {y}")   # Для отладки

    # 3. Вводим ответ в текстовое поле
    input_field = browser.find_element(By.CSS_SELECTOR, "input[id='answer']")
    input_field.send_keys(y)

    # 4. Отмечаем checkbox "I'm the robot"
    checkbox = browser.find_element(By.CSS_SELECTOR, "input[type='checkbox'][id='robotCheckbox']")
    checkbox.click()

    # 5. Выбираем radiobutton "Robots rule!"
    radiobutton = browser.find_element(By.CSS_SELECTOR, "input[type='radio'][id='robotsRule']")
    radiobutton.click()

    # 6. Нажимаем кнопку Submit
    button = browser.find_element(By.CSS_SELECTOR, "button[type='submit']")
    button.click()

    # Ждем загрузки страницы с результатом
    time.sleep(5)

finally:
    # Даем время скопировать код и закрываем браузер
    time.sleep(10)
    browser.quit()
    