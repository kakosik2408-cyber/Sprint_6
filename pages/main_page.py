from pages.base_page import BasePage 
from locators.main_page_locators import MainPageLocators
import allure
from selenium.webdriver.common.by import By


class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = MainPageLocators()
    
    @allure.step('Нажать на вопрос №{question_number}')
    def click_question(self, question_number):
        question_locator = self.locators.ALL_QUESTIONS[question_number]
        self.scroll_to_element(question_locator)
        self.click_on_element(question_locator)
    
    @allure.step('Получить текст ответа на вопрос №{question_number}')
    def get_answer_text(self, question_number):
        answer_locator = self.locators.ALL_ANSWERS[question_number]
        return self.get_element_text(answer_locator)
    
    @allure.step('Нажать на кнопку "Заказать" вверху')
    def click_order_button_top(self):
        self.click_on_element(self.locators.ORDER_BUTTON_TOP)
    
    @allure.step('Нажать на кнопку "Заказать" внизу')
    def click_order_button_bottom(self):
        self.scroll_to_element(self.locators.ORDER_BUTTON_BOTTOM)
        self.click_on_element(self.locators.ORDER_BUTTON_BOTTOM)
    
    @allure.step('Нажать на логотип "Самокат"')
    def click_scooter_logo(self):
        self.click_on_element(self.locators.SCOOTER_LOGO)
    
    @allure.step('Нажать на логотип "Яндекс"')
    def click_yandex_logo(self):
        self.click_on_element(self.locators.YANDEX_LOGO)
    
    @allure.step('Проверить переход на Дзен')
    def check_dzen_redirect(self):
        self.wait.until(lambda driver: len(driver.window_handles) > 1)
        self.switch_to_new_window()
        current_url = self.get_current_url()
        return 'dzen.ru' in current_url
    
    @allure.step('Закрыть баннер с куки')
    def close_cookies(self):
        try:
            cookie_button = (By.XPATH, "//button[text()='да все привыкли']")
            if self.is_element_displayed(cookie_button):
                self.click_on_element(cookie_button)
        except:
            pass