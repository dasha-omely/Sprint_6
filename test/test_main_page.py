import pytest
from selenium import webdriver
from pages.main_page import MainPage
from data import FAQ_DATA, MAIN_PAGE_URL

class TestMainPage:

    driver = None

    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Firefox()

    @pytest.mark.parametrize('question_number, expected_answer', FAQ_DATA)
    def test_questions_answers_text(self, question_number, expected_answer):
        self.driver.get(MAIN_PAGE_URL)

        main_page = MainPage(self.driver)
    
        main_page.wait_for_load_main_page()
        main_page.scroll_to_questions(question_number)
        main_page.click_question_button(question_number)
        assert main_page.get_answer_text(question_number) == expected_answer, 'Текст ответа не совпадает с ожидаемым' 
       
    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
