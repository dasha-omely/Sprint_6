from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import ElementClickInterceptedException
import allure

class BasePage:

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Дождаться видимости элемента')
    def wait_for_element_visible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(expected_conditions.visibility_of_element_located(locator))

    @allure.step('Прокрутить страницу к элементу')
    def scroll_to_element(self, locator):
        element = self.wait_for_element_visible(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

    @allure.step('Нажать на элемент')
    def click_element(self, locator, timeout=10):
        def try_click(driver):
            element = expected_conditions.element_to_be_clickable(locator)(driver)
            if not element:
                return False
            try:
                element.click()
                return True
            except ElementClickInterceptedException:
                return False
        WebDriverWait(self.driver, timeout).until(try_click, message='Не удалось нажать на элемент')

    @allure.step('Получить текст элемента')
    def get_element_text(self, locator):
        return self.wait_for_element_visible(locator).text

    @allure.step('Открыть страницу {url}')
    def open_page(self, url):
        self.driver.get(url)

    @allure.step('Заполнить поле')
    def fill_input(self, locator, text):
        element = self.wait_for_element_visible(locator)
        element.clear()
        element.send_keys(text)

    @allure.step('Дождаться перехода на страницу {url}')
    def wait_for_url(self, url, timeout=10):
        WebDriverWait(self.driver,timeout).until(expected_conditions.url_to_be(url))

    @allure.step('Получить адрес текущей страницы')
    def get_current_url(self):
        return self.driver.current_url

    @allure.step('Получить список открытых окон')
    def get_window_handles(self):
        return set(self.driver.window_handles)

    @allure.step('Переключиться в новое окно')
    def switch_to_new_window(self, old_windows, timeout=10):
        WebDriverWait(self.driver, timeout).until(expected_conditions.new_window_is_opened(old_windows))
        new_windows = self.get_window_handles() - old_windows
        new_window = new_windows.pop()
        self.driver.switch_to.window(new_window)
