from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

# Функция для вычисления значения (из предыдущей задачи)
def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))

try:
    # Открываем страницу
    link = "http://suninjuly.github.io/get_attribute.html"
    browser = webdriver.Chrome()
    browser.get(link)

    # 1. Находим элемент-картинку (сундук)
    treasure_img = browser.find_element(By.CSS_SELECTOR, "img#treasure")

    # 2. Получаем значение атрибута valuex
    x = treasure_img.get_attribute("valuex")
    print(f"Значение x из атрибута: {x}")  # Для отладки

    # 3. Вычисляем значение функции
    y = calc(x)
    print(f"Вычисленный ответ: {y}")  # Для отладки

    # 4. Вводим ответ в текстовое поле
    input_field = browser.find_element(By.CSS_SELECTOR, "input#answer")
    input_field.send_keys(y)

    # 5. Отмечаем checkbox "I'm the robot"
    checkbox = browser.find_element(By.CSS_SELECTOR, "input#robotCheckbox")
    checkbox.click()

    # 6. Выбираем radiobutton "Robots rule!"
    radiobutton = browser.find_element(By.CSS_SELECTOR, "input#robotsRule")
    radiobutton.click()

    # 7. Нажимаем кнопку Submit
    button = browser.find_element(By.CSS_SELECTOR, "button[type='submit']")
    button.click()

    # Ждем загрузки страницы с результатом
    time.sleep(5)

finally:
    # Даем время скопировать код и закрываем браузер
    time.sleep(10)
    browser.quit()
    