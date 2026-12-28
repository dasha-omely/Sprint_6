from selenium.webdriver.common.by import By

ORDER_BUTTON_1 = [By.CSS_SELECTOR,'.Header_Nav__AGCXC .Button_Button__ra12g']
ORDER_BUTTON_2 = [ By.CSS_SELECTOR, '[class*="Home_FinishButton"] button']
ORDER_HEADER = [By.CLASS_NAME, 'Order_Header__BZXOb']
NAME_INPUT = [By.XPATH, "//input[@placeholder='* Имя']"]
SURNAME_INPUT = [By.XPATH, "//input[@placeholder='* Фамилия']"]
ADDRESS_INPUT = [By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']"]
PHONE_INPUT = [By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']"]
METRO_STATION_BUTTON = [By.CLASS_NAME, 'select-search__input']
METRO_SOKOLNIKI = [By.XPATH,"//button[normalize-space(.)='Сокольники']"]
METRO_TVERSKAYA = [By.XPATH,"//button[normalize-space(.)='Тверская']"]
NEXT_BUTTON = [By.XPATH, "//button[text()='Далее']"]
RENT_HEADER = [By.XPATH, "//div[text()='Про аренду']"]
