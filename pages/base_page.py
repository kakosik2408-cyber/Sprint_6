from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from data.data import Urls
import allure

class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.base_url = Urls.MAIN_PAGE
    
    @allure.step('Открыть главную страницу')
    def go_to_site(self):
        self.driver.get(self.base_url)
    
    @allure.step('Перейти на последнюю вкладку')
    def switch_to_new_window(self):
        handles = self.driver.window_handles
        self.driver.switch_to.window(handles[-1])
    
    @allure.step('Вернуться на первую вкладку') 
    def switch_to_main_window(self):
        self.driver.switch_to.window(self.driver.window_handles[0])
    
    @allure.step('Дождаться видимости элемента')
    def wait_for_element_visible(self, element_locator):
        return self.wait.until(EC.visibility_of_element_located(element_locator))
    
    @allure.step('Дождаться кликабельности элемента')
    def wait_for_element_clickable(self, element_locator):
        return self.wait.until(EC.element_to_be_clickable(element_locator))
    
    @allure.step('Прокрутить к элементу')
    def scroll_to_element(self, locator):
        element = self.driver.find_element(*locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
    
    @allure.step('Кликнуть по элементу')
    def click_on_element(self, locator):
        element = self.wait_for_element_clickable(locator)
        element.click()
    
    @allure.step('Заполнить поле')
    def fill_field(self, text, locator):
        field = self.wait_for_element_clickable(locator)
        field.clear()
        field.send_keys(text)
    
    @allure.step('Получить текст элемента')
    def get_element_text(self, locator):
        element = self.wait_for_element_visible(locator)
        return element.text
    
    @allure.step('Проверить отображение элемента')
    def is_element_displayed(self, locator):
        try:
            element = self.wait_for_element_visible(locator)
            return element.is_displayed()
        except:
            return False
    
    @allure.step('Получить текущий URL')
    def get_current_url(self):
        return self.driver.current_url