from selenium import webdriver
from selenium.webdriver.common.by import By
import time

try:
    # Открываем страницу с XPath формой
    link = "http://suninjuly.github.io/find_xpath_form"
    browser = webdriver.Chrome()
    browser.get(link)

    # Заполняем форму
    input1 = browser.find_element(By.TAG_NAME, "input")
    input1.send_keys("Ivan")
    input2 = browser.find_element(By.NAME, "last_name")
    input2.send_keys("Petrov")
    input3 = browser.find_element(By.CLASS_NAME, "city")
    input3.send_keys("Smolensk")
    input4 = browser.find_element(By.ID, "country")
    input4.send_keys("Russia")

    # Ищем кнопку по XPath с текстом "Submit" и кликаем
    button = browser.find_element(By.XPATH, "//button[text()='Submit']")
    button.click()

    # Даем время для загрузки страницы с результатом
    time.sleep(5)

finally:
    # УСПЕВАЕМ СКОПИРОВАТЬ КОД за 30 секунд
    time.sleep(30)
    # закрываем браузер после всех манипуляций
    browser.quit()