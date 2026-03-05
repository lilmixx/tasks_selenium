from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

# Функция для вычисления значения
def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))

try:
    # Открываем страницу
    link = "https://SunInJuly.github.io/execute_script.html"
    browser = webdriver.Chrome()
    browser.get(link)

    # 1. Считываем значение x
    x_element = browser.find_element(By.CSS_SELECTOR, "span#input_value")
    x = x_element.text
    print(f"Найденное значение x: {x}")

    # 2. Вычисляем значение функции
    y = calc(x)
    print(f"Вычисленный ответ: {y}")

    # 3. Вводим ответ в текстовое поле
    input_field = browser.find_element(By.CSS_SELECTOR, "input#answer")
    input_field.send_keys(y)

    # 4. Отмечаем checkbox "I'm the robot"
    checkbox = browser.find_element(By.CSS_SELECTOR, "input#robotCheckbox")
    checkbox.click()

    # 5. Переключаем radiobutton "Robots rule!"
    radiobutton = browser.find_element(By.CSS_SELECTOR, "input#robotsRule")
    
    # Прокручиваем страницу, чтобы radiobutton стал видимым (если перекрыт футером)
    browser.execute_script("return arguments[0].scrollIntoView(true);", radiobutton)
    radiobutton.click()

    # 6. Нажимаем кнопку Submit (также может быть перекрыта футером)
    button = browser.find_element(By.CSS_SELECTOR, "button[type='submit']")
    
    # Дополнительная прокрутка до кнопки для надежности
    browser.execute_script("return arguments[0].scrollIntoView(true);", button)
    button.click()

    # Ждем загрузки страницы с результатом
    time.sleep(5)

finally:
    # Даем время скопировать код и закрываем браузер
    time.sleep(10)
    browser.quit()
    