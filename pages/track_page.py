from pages.base_page import BasePage
from locators.base_page_locators import SCOOTER_BUTTON
from locators.track_page_locators import LOOK_BUTTON
from data import MAIN_PAGE_URL
import allure

class TrackPage(BasePage):

    @allure.step('Дождаться загрузки страницы статуса заказа')
    def wait_for_load_track_page(self):
        self.wait_for_element_visible(LOOK_BUTTON)

    @allure.step('Перейти на главную страницу через логотип самоката')
    def click_scooter_button(self):
        self.click_element(SCOOTER_BUTTON)
        self.wait_for_url(MAIN_PAGE_URL)
