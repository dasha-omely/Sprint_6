import pytest
from selenium import webdriver
from pages.main_page import MainPage
from pages.order_page import OrderPage
from pages.rent_page import RentPage
from pages.track_page import TrackPage
from data import MAIN_PAGE_URL, YA_PAGE_URL, ORDER_DATA

class TestOrderScooter:

    driver = None

    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Firefox()

    @pytest.mark.parametrize('button_number, customer_data',[(1, ORDER_DATA[0]),(2, ORDER_DATA[1]),])
    def test_order_scooter(self, button_number, customer_data):
        name, surname, address, phone, comment = customer_data
        self.driver.get(MAIN_PAGE_URL)
        main_page = MainPage(self.driver)
        main_page.wait_for_load_main_page()

        order_page = OrderPage(self.driver) 
        if button_number == 1:
            order_page.click_order1_button()
        else:
            order_page.click_order2_button()
        order_page.fill_customer_info(name, surname, address, phone)
        assert order_page.is_rent_header_displayed(), ('Не появился заголовок «Про аренду»')

        rent_page = RentPage(self.driver)
        if button_number == 1:
            rent_page.fill_rent_info_1(comment)
        else:
            rent_page.fill_rent_info_2(comment)
        assert rent_page.is_order_modal_header_displayed(), ('Не появилось сообщение «Заказ оформлен»')
        rent_page.click_see_status_button()

        track_page = TrackPage(self.driver)
        track_page.click_scooter_button()
        assert self.driver.current_url == MAIN_PAGE_URL
        track_page.click_yandex_button()
        assert self.driver.current_url == YA_PAGE_URL

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
