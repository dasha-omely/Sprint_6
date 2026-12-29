from locators.order_page_locators import ORDER_HEADER, NAME_INPUT, SURNAME_INPUT, ADDRESS_INPUT, PHONE_INPUT, METRO_STATION_BUTTON, METRO_SOKOLNIKI, NEXT_BUTTON
from pages.base_page import BasePage
import allure

class OrderPage(BasePage):

    @allure.step('Дождаться загрузки формы заказа')
    def wait_for_load_order_page(self):
        self.wait_for_element_visible(ORDER_HEADER)

    @allure.step('Заполнить имя')
    def set_name(self, name):
        self.fill_input(NAME_INPUT, name)

    @allure.step('Заполнить фамилию')
    def set_surname(self, surname):
        self.fill_input(SURNAME_INPUT, surname)

    @allure.step('Заполнить адрес')
    def set_address(self, address):
        self.fill_input(ADDRESS_INPUT, address)

    @allure.step('Заполнить телефон')
    def set_phone(self, phone):
        self.fill_input(PHONE_INPUT, phone)

    @allure.step('Выбрать станцию метро')
    def set_metro_station(self):
        self.click_element(METRO_STATION_BUTTON)
        self.click_element(METRO_SOKOLNIKI)

    @allure.step('Нажать кнопку «Далее»')
    def click_next_button(self):
        self.click_element(NEXT_BUTTON)

    @allure.step('Заполнить данные заказчика и перейти к аренде')
    def fill_customer_info(self, name, surname, address, phone):
        self.wait_for_load_order_page()
        self.set_name(name)
        self.set_surname(surname)
        self.set_address(address)
        self.set_phone(phone)
        self.set_metro_station()
        self.click_next_button()
