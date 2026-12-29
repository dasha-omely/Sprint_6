from pages.main_page import MainPage
from pages.order_page import OrderPage
from pages.rent_page import RentPage
from pages.track_page import TrackPage
from data import MAIN_PAGE_URL, YA_PAGE_URL, ORDER_DATA
import allure

class TestOrderScooter:

    @allure.title('Заказ самоката через верхнюю кнопку')
    def test_order_scooter_top_button(self, driver):
        name, surname, address, phone, comment = ORDER_DATA[0]
        main_page = MainPage(driver)
        main_page.open_page(MAIN_PAGE_URL)
        main_page.wait_for_load_main_page()
        main_page.click_order1_button()

        order_page = OrderPage(driver) 
        order_page.fill_customer_info(name, surname, address, phone)
        
        rent_page = RentPage(driver)
        assert rent_page.is_rent_header_displayed(), ('Не появился заголовок «Про аренду»')
      
        rent_page.fill_rent_info_1(comment)
        assert rent_page.is_order_modal_header_displayed(), ('Не появилось сообщение «Заказ оформлен»')
        rent_page.click_see_status_button()

        track_page = TrackPage(driver)
        track_page.wait_for_load_track_page()
        track_page.click_scooter_button()
        assert main_page.get_current_url() == MAIN_PAGE_URL
        main_page.click_yandex_button()
        assert main_page.get_current_url() == YA_PAGE_URL

    @allure.title('Заказ самоката через нижнюю кнопку')
    def test_order_scooter_bottom_button(self, driver):
        name, surname, address, phone, comment = ORDER_DATA[1]
        main_page = MainPage(driver)
        main_page.open_page(MAIN_PAGE_URL)
        main_page.wait_for_load_main_page()
        main_page.click_order2_button()

        order_page = OrderPage(driver) 
        order_page.fill_customer_info(name, surname, address, phone)
        
        rent_page = RentPage(driver)
        assert rent_page.is_rent_header_displayed(), ('Не появился заголовок «Про аренду»')
      
        rent_page.fill_rent_info_2(comment)
        assert rent_page.is_order_modal_header_displayed(), ('Не появилось сообщение «Заказ оформлен»')
        rent_page.click_see_status_button()

        track_page = TrackPage(driver)
        track_page.wait_for_load_track_page()
        track_page.click_scooter_button()
        assert main_page.get_current_url() == MAIN_PAGE_URL
        main_page.click_yandex_button()
        assert main_page.get_current_url() == YA_PAGE_URL
