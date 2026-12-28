from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators.rent_page_locators import DATEPICKER_INPUT, NEXT_MONTH_BUTTON, DAY_004_BUTTON, DROP_DOWN_BUTTON, ONE_DAY_OPTION, BLACK_COLOR_CHECKBOX, COMMENT_INPUT, ORDER_BUTTON_3, CONFIRM_ORDER_BUTTON, SEE_STATUS_BUTTON, ORDER_MODAL_HEADER, DAY_010_BUTTON, TWO_DAYS_OPTION, GREY_COLOR_CHECKBOX
from locators.track_page_locators import LOOK_BUTTON

class RentPage:
    def __init__(self, driver):
        self.driver = driver

    def click_date_input(self):
        self.driver.find_element(*DATEPICKER_INPUT).click()

    def wait_for_load_calendar(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.element_to_be_clickable(NEXT_MONTH_BUTTON)).click()

    def set_order_date_004(self):
        self.driver.find_element(*DAY_004_BUTTON).click()

    def set_order_date_010(self):
        self.driver.find_element(*DAY_010_BUTTON).click()

    def click_drop_down_button(self):
        self.driver.find_element(*DROP_DOWN_BUTTON).click()

    def wait_for_one_day_option_set(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.element_to_be_clickable(ONE_DAY_OPTION)).click()

    def wait_for_two_days_option_set(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.element_to_be_clickable(TWO_DAYS_OPTION)).click()

    def set_scooter_color_black(self):
        self.driver.find_element(*BLACK_COLOR_CHECKBOX).click()

    def set_scooter_color_grey(self):
        self.driver.find_element(*GREY_COLOR_CHECKBOX).click()

    def set_comment(self, comment):
        self.driver.find_element(*COMMENT_INPUT).send_keys(comment)

    def click_order3_button(self):
        self.driver.find_element(*ORDER_BUTTON_3).click()
        WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(CONFIRM_ORDER_BUTTON)).click()

    def fill_rent_info_1(self, comment):
        self.click_date_input()
        self.wait_for_load_calendar()
        self.set_order_date_004()
        self.click_drop_down_button()
        self.wait_for_one_day_option_set()
        self.set_scooter_color_black()
        self.set_comment(comment)  
        self.click_order3_button()

    def fill_rent_info_2(self, comment):
        self.click_date_input()
        self.wait_for_load_calendar()
        self.set_order_date_010()
        self.click_drop_down_button()
        self.wait_for_two_days_option_set()
        self.set_scooter_color_grey()
        self.set_comment(comment)  
        self.click_order3_button()

    def is_order_modal_header_displayed(self):
        header = WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(ORDER_MODAL_HEADER))
        return header.is_displayed()

    def click_see_status_button(self):
        self.driver.find_element(*SEE_STATUS_BUTTON).click()
        WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(LOOK_BUTTON))
