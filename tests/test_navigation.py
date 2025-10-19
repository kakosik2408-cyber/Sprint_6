from pages.main_page import MainPage
from data.data import Urls
import allure
import time

class TestLogo:
    
    @allure.title('Проверка перехода в Дзен через логотип Яндекс')
    @allure.description('При клике на логотип Яндекса открывается Дзен в новой вкладке')
    def test_yandex_logo_opens_dzen(self, driver):
        main_page = MainPage(driver)
        
        with allure.step('Открываем главную страницу'):
            main_page.go_to_site()
        
        with allure.step('Нажимаем на логотип Яндекс'):
            main_page.click_yandex_logo()
            time.sleep(3)  # Даем время для открытия новой вкладки
        
        with allure.step('Проверяем переход на Дзен'):
            assert main_page.check_dzen_redirect()
   
    @allure.title('Проверка возврата на главную через логотип Самоката')
    @allure.description('Логотип Самоката всегда ведет на начальную страницу сервиса')
    def test_scooter_logo_returns_to_main_page(self, driver):
        main_page = MainPage(driver)
        
        with allure.step('Открываем главную страницу'):
            main_page.go_to_site()
        
        with allure.step('Переходим на страницу заказа'):
            main_page.click_order_button_top()
        
        with allure.step('Нажимаем на логотип Самоката'):
            main_page.click_scooter_logo()

        with allure.step('Проверяем возврат на главную страницу'):
            current_url = main_page.get_current_url()
            assert current_url == Urls.MAIN_PAGE