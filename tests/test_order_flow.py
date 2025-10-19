import pytest
import allure
from pages.main_page import MainPage
from pages.order_page import OrderPage
from data.data import FAQData

class TestOrderPage:
    @allure.title('Тест аренды самоката')
    @allure.description('Сквозное тестирование позитивного сценария с двух кнопок входа')
    @pytest.mark.parametrize('button, users', [
        ('top', FAQData.USER_1),
        ('bottom', FAQData.USER_2)
    ])
    def test_order_a_scooter(self, driver, users, button):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        with allure.step(f'Оформление заказа через кнопку "{button}" для {users["name"]}'):
            main_page.go_to_site()
            main_page.close_cookies()

            if button == 'top':
                main_page.click_order_button_top()
            else:
                main_page.click_order_button_bottom()

            order_page.fill_personal_info(users)
            order_page.fill_rental_info(users)
            assert order_page.check_success_order() == True