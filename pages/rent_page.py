from locators.rent_page_locators import DATEPICKER_INPUT, NEXT_MONTH_BUTTON, DAY_004_BUTTON, DROP_DOWN_BUTTON, ONE_DAY_OPTION, BLACK_COLOR_CHECKBOX, COMMENT_INPUT, ORDER_BUTTON_3, CONFIRM_ORDER_BUTTON, SEE_STATUS_BUTTON, ORDER_MODAL_HEADER, DAY_010_BUTTON, TWO_DAYS_OPTION, GREY_COLOR_CHECKBOX, RENT_HEADER
from pages.base_page import BasePage
import allure

class RentPage(BasePage):

    @allure.step('Проверить появление заголовка «Про аренду»')
    def is_rent_header_displayed(self):
        return self.wait_for_element_visible(RENT_HEADER).is_displayed()

    @allure.step('Открыть календарь')
    def click_date_input(self):
        self.click_element(DATEPICKER_INPUT)

    @allure.step('Перейти к следующему месяцу в календаре')
    def wait_for_load_calendar(self):
        self.click_element(NEXT_MONTH_BUTTON)

    @allure.step('Выбрать 4-е число')
    def set_order_date_004(self):
        self.click_element(DAY_004_BUTTON)

    @allure.step('Выбрать 10-е число')
    def set_order_date_010(self):
        self.click_element(DAY_010_BUTTON)

    @allure.step('Открыть список сроков аренды')
    def click_drop_down_button(self):
        self.click_element(DROP_DOWN_BUTTON)

    @allure.step('Выбрать аренду на сутки')
    def wait_for_one_day_option_set(self):
        self.click_element(ONE_DAY_OPTION)

    @allure.step('Выбрать аренду на двое суток')
    def wait_for_two_days_option_set(self):
        self.click_element(TWO_DAYS_OPTION)

    @allure.step('Выбрать чёрный цвет')
    def set_scooter_color_black(self):
        self.click_element(BLACK_COLOR_CHECKBOX)

    @allure.step('Выбрать серый цвет')
    def set_scooter_color_grey(self):
        self.click_element(GREY_COLOR_CHECKBOX)

    @allure.step('Заполнить комментарий для курьера')
    def set_comment(self, comment):
        self.fill_input(COMMENT_INPUT, comment)

    @allure.step('Оформить и подтвердить заказ')
    def click_order3_button(self):
        self.click_element(ORDER_BUTTON_3)
        self.click_element(CONFIRM_ORDER_BUTTON)

    @allure.step('Заполнить аренду: 4-е число, одни сутки, чёрный самокат')
    def fill_rent_info_1(self, comment):
        self.click_date_input()
        self.wait_for_load_calendar()
        self.set_order_date_004()
        self.click_drop_down_button()
        self.wait_for_one_day_option_set()
        self.set_scooter_color_black()
        self.set_comment(comment)  
        self.click_order3_button()

    @allure.step('Заполнить аренду: 10-е число, двое суток, серый самокат')
    def fill_rent_info_2(self, comment):
        self.click_date_input()
        self.wait_for_load_calendar()
        self.set_order_date_010()
        self.click_drop_down_button()
        self.wait_for_two_days_option_set()
        self.set_scooter_color_grey()
        self.set_comment(comment)  
        self.click_order3_button()

    @allure.step('Проверить появление сообщения об успешном заказе')
    def is_order_modal_header_displayed(self):
        return self.wait_for_element_visible(ORDER_MODAL_HEADER).is_displayed()

    @allure.step('Нажать кнопку «Посмотреть статус»')
    def click_see_status_button(self):
        self.click_element(SEE_STATUS_BUTTON)
