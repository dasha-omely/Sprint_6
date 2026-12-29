import pytest
from pages.main_page import MainPage
from data import FAQ_DATA, MAIN_PAGE_URL
import allure

class TestMainPage:

    @allure.title('Проверка ответа на вопрос {question_number}')
    @pytest.mark.parametrize('question_number, expected_answer', FAQ_DATA)
    def test_questions_answers_text(self, driver, question_number, expected_answer):

        main_page = MainPage(driver)
        main_page.open_page(MAIN_PAGE_URL)
    
        main_page.wait_for_load_main_page()
        main_page.scroll_to_questions(question_number)
        main_page.click_question_button(question_number)
        assert main_page.get_answer_text(question_number) == expected_answer, 'Текст ответа не совпадает с ожидаемым' 
