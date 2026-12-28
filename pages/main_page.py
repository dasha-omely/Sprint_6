from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators.main_page_locators import HOME_HEADER, QUESTION, ANSWER
from selenium.common.exceptions import ElementClickInterceptedException

class MainPage:
    def __init__(self, driver):
        self.driver = driver

    def wait_for_load_main_page(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(HOME_HEADER))

    def scroll_to_questions(self, question_number):
        locator = (QUESTION[0],QUESTION[1].format(question_number))

        question = WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", question)

    def click_question_button(self, question_number):
        locator = (QUESTION[0],QUESTION[1].format(question_number))
        def try_click(driver):
            try:
                driver.find_element(*locator).click()
                return True
            except ElementClickInterceptedException:
                return False
        WebDriverWait(self.driver,10).until(try_click, message='Вопрос остаётся перекрыт другим элементом')

    def get_answer_text(self, question_number):
        locator = (ANSWER[0], ANSWER[1].format(question_number))
        answer = WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(locator))
        return answer.text
