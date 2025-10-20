from pages.main_page import MainPage
from data.data import Urls
import allure


class TestLogo:
    
    @allure.title('Проверка перехода в Дзен через логотип Яндекс')
    @allure.description('При клике на логотип Яндекса открывается Дзен в новой вкладке')
    def test_yandex_logo_opens_dzen(self, driver):
        main_page = MainPage(driver)
        
        with allure.step('Открываем главную страницу'):
            main_page.go_to_site()
        
        with allure.step('Нажимаем на логотип Яндекс'):
            main_page.click_yandex_logo()
        
        with allure.step('Переходим на новую вкладку'):
            main_page.switch_to_new_window()
        
        with allure.step('Проверяем переход на Дзен'):
            # Ждем загрузки Дзена и проверяем URL
            main_page.wait_for_url(Urls.DZEN_PAGE)
            current_url = main_page.get_current_url()
            assert current_url == Urls.DZEN_PAGE
        
        with allure.step('Возвращаемся на основную вкладку'):
            main_page.switch_to_main_window()
   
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
            main_page.wait_for_url(Urls.MAIN_PAGE)
            current_url = main_page.get_current_url()
            assert current_url == Urls.MAIN_PAGE