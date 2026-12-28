from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators.base_page_locators import SCOOTER_BUTTON, YANDEX_BUTTON
from data import MAIN_PAGE_URL, YA_PAGE_URL

class TrackPage:
    def __init__(self, driver):
        self.driver = driver
       
    def click_scooter_button(self):
        self.driver.find_element(*SCOOTER_BUTTON).click()
        WebDriverWait(self.driver, 10).until(expected_conditions.url_to_be(MAIN_PAGE_URL))

    def click_yandex_button(self):
        old_window = set(self.driver.window_handles)
        WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable(YANDEX_BUTTON)).click()
        WebDriverWait(self.driver, 10).until(expected_conditions.new_window_is_opened(old_window))
        new_window = (set(self.driver.window_handles) - old_window).pop()
        self.driver.switch_to.window(new_window)
        WebDriverWait(self.driver, 15).until(expected_conditions.url_to_be(YA_PAGE_URL))
