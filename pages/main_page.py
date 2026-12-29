from locators.main_page_locators import HOME_HEADER, QUESTION, ANSWER, ORDER_BUTTON_1, ORDER_BUTTON_2
from pages.base_page import BasePage
from locators.base_page_locators import YANDEX_BUTTON
from data import YA_PAGE_URL
import allure

class MainPage(BasePage):

    @allure.step('Дождаться загрузки главной страницы')
    def wait_for_load_main_page(self):
        self.wait_for_element_visible(HOME_HEADER)

    @allure.step('Прокрутить страницу к вопросу {question_number}')
    def scroll_to_questions(self, question_number):
        locator = (QUESTION[0],QUESTION[1].format(question_number))
        self.scroll_to_element(locator)

    @allure.step('Нажать на вопрос {question_number}')
    def click_question_button(self, question_number):
        locator = (QUESTION[0],QUESTION[1].format(question_number))
        self.click_element(locator)

    @allure.step('Получить текст ответа на вопрос {question_number}')
    def get_answer_text(self, question_number):
        locator = (ANSWER[0], ANSWER[1].format(question_number))
        return self.get_element_text(locator)
    
    @allure.step('Нажать верхнюю кнопку «Заказать»')
    def click_order1_button(self):
        self.click_element(ORDER_BUTTON_1)

    @allure.step('Нажать нижнюю кнопку «Заказать»')
    def click_order2_button(self):
        self.scroll_to_element(ORDER_BUTTON_2)
        self.click_element(ORDER_BUTTON_2)

    @allure.step('Открыть страницу Яндекса в новом окне')
    def click_yandex_button(self):
        old_window = self.get_window_handles()
        self.click_element(YANDEX_BUTTON)
        self.switch_to_new_window(old_window)
        self.wait_for_url(YA_PAGE_URL, timeout=15)
