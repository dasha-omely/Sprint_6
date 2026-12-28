from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators.order_page_locators import ORDER_BUTTON_1, ORDER_HEADER, NAME_INPUT, SURNAME_INPUT, ADDRESS_INPUT, PHONE_INPUT, METRO_STATION_BUTTON, METRO_SOKOLNIKI, NEXT_BUTTON, RENT_HEADER, ORDER_BUTTON_2

class OrderPage:
    def __init__(self, driver):
        self.driver = driver

    def click_order1_button(self):
        self.driver.find_element(*ORDER_BUTTON_1).click()

    def click_order2_button(self):
        button = WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(ORDER_BUTTON_2))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", button)
        button.click()

    def wait_for_load_order_page(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(ORDER_HEADER))

    def set_name(self, name):
        self.driver.find_element(*NAME_INPUT).send_keys(name)
    
    def set_surname(self, surname):
        self.driver.find_element(*SURNAME_INPUT).send_keys(surname)

    def set_address(self, address):
        self.driver.find_element(*ADDRESS_INPUT).send_keys(address)

    def set_phone(self, phone):
        self.driver.find_element(*PHONE_INPUT).send_keys(phone)

    def set_metro_station(self):
        self.driver.find_element(*METRO_STATION_BUTTON).click()
        WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(METRO_SOKOLNIKI)).click()

    def click_next_button(self):
        self.driver.find_element(*NEXT_BUTTON).click()
        WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(RENT_HEADER))

    def fill_customer_info(self, name, surname, address, phone):
        self.wait_for_load_order_page()
        self.set_name(name)
        self.set_surname(surname)
        self.set_address(address)
        self.set_phone(phone)
        self.set_metro_station()
        self.click_next_button()

    def is_rent_header_displayed(self):
        return self.driver.find_element(*RENT_HEADER).is_displayed()
