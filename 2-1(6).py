from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

# Функция для вычисления значения (из предыдущих задач)
def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))

try:
    # Открываем страницу
    link = "http://suninjuly.github.io/alert_accept.html"
    browser = webdriver.Chrome()
    browser.get(link)

    # 1. Нажимаем на кнопку "I want to go on a magical journey!"
    button = browser.find_element(By.CSS_SELECTOR, "button[type='submit']")
    button.click()

    # 2. Переключаемся на confirm окно и принимаем его
    confirm = browser.switch_to.alert
    confirm.accept()  # Нажимаем "OK"
    # Если бы нужно было отменить, использовали бы confirm.dismiss()

    # 3. После принятия confirm открывается новая страница с задачей
    # Ждем немного для загрузки страницы
    time.sleep(1)

    # 4. Считываем значение x на новой странице
    x_element = browser.find_element(By.CSS_SELECTOR, "span#input_value")
    x = x_element.text
    print(f"Найденное значение x: {x}")

    # 5. Вычисляем значение функции
    y = calc(x)
    print(f"Вычисленный ответ: {y}")

    # 6. Вводим ответ в текстовое поле
    input_field = browser.find_element(By.CSS_SELECTOR, "input#answer")
    input_field.send_keys(y)

    # 7. Нажимаем кнопку Submit
    submit_button = browser.find_element(By.CSS_SELECTOR, "button[type='submit']")
    submit_button.click()

    # Ждем загрузки страницы с результатом
    time.sleep(5)

finally:
    # Даем время скопировать код
    time.sleep(10)
    # Закрываем браузер
    browser.quit()
    