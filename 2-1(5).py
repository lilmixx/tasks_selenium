from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os

try:
    # Открываем страницу
    link = "http://suninjuly.github.io/file_input.html"
    browser = webdriver.Chrome()
    browser.get(link)

    # 1. Заполняем текстовые поля
    # Поле "First name"
    first_name = browser.find_element(By.CSS_SELECTOR, "input[name='firstname']")
    first_name.send_keys("Ivan")
    
    # Поле "Last name"
    last_name = browser.find_element(By.CSS_SELECTOR, "input[name='lastname']")
    last_name.send_keys("Petrov")
    
    # Поле "Email"
    email = browser.find_element(By.CSS_SELECTOR, "input[name='email']")
    email.send_keys("ivan.petrov@example.com")

    # 2. Подготавливаем файл для загрузки
    # Создаем пустой текстовый файл в текущей директории
    filename = "bio.txt"
    filepath = os.path.join(os.getcwd(), filename)
    
    with open(filepath, "w") as file:
        file.write("This is my short bio for the form.")
    
    print(f"Файл создан: {filepath}")

    # 3. Загружаем файл
    # Находим элемент input с типом file
    file_input = browser.find_element(By.CSS_SELECTOR, "input[type='file']")
    # Отправляем путь к файлу
    file_input.send_keys(filepath)

    # 4. Нажимаем кнопку Submit
    button = browser.find_element(By.CSS_SELECTOR, "button[type='submit']")
    button.click()

    # Ждем загрузки страницы с результатом
    time.sleep(5)

finally:
    # Даем время скопировать код
    time.sleep(10)
    # Удаляем созданный файл после завершения
    if os.path.exists(filepath):
        os.remove(filepath)
        print(f"Файл {filename} удален")
    
    # Закрываем браузер
    browser.quit()
    