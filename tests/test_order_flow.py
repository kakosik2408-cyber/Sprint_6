import pytest
import allure
from pages.main_page import MainPage
from pages.order_page import OrderPage
from data.data import FAQData


class TestOrderPage:
    
    @allure.title('Заказ самоката через верхнюю кнопку - Анастасия')
    def test_order_scooter_via_top_button_anastasia(self, driver):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        users = FAQData.USER_1

        with allure.step('Оформление заказа через верхнюю кнопку для Анастасии'):
            main_page.go_to_site()
            main_page.close_cookies()
            main_page.click_order_button_top()

            order_page.fill_personal_info(users)
            order_page.fill_rental_info(users)
            assert order_page.check_success_order() == True

    @allure.title('Заказ самоката через нижнюю кнопку - Ксения')
    def test_order_scooter_via_bottom_button_ksenia(self, driver):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        users = FAQData.USER_2

        with allure.step('Оформление заказа через нижнюю кнопку для Ксении'):
            main_page.go_to_site()
            main_page.close_cookies()
            main_page.click_order_button_bottom()

            order_page.fill_personal_info(users)
            order_page.fill_rental_info(users)
            assert order_page.check_success_order() == True