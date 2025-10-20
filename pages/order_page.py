from locators.order_page_locators import OrderPageLocators 
from pages.base_page import BasePage
import allure


class OrderPage(BasePage):
    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout) 
        self.locators = OrderPageLocators()

    @allure.step('Заполнить поле станции метро')
    def input_field_station(self, station):
        self.fill_field(station, self.locators.FIELD_STATION)
        station_locator = self.locators.get_station_locator(station)
        self.wait_for_element_clickable(station_locator)
        self.click_on_element(station_locator)

    @allure.step('Проверить успешное оформление заказа')
    def check_success_order(self):
        try:
            success_element = self.wait_for_element_visible(self.locators.SUCCESS_BUTTON)
            return True
        except:
            return False

    @allure.step('Выбрать срок аренды: {period_type}')
    def select_period(self, period_type):
        self.click_on_element(self.locators.RENTAL_PERIOD_FIELD)
        self.wait_for_element_visible(self.locators.RENTAL_PERIOD_1_DAY)
        
        period_map = {
            'сутки': self.locators.RENTAL_PERIOD_1_DAY,
            'трое суток': self.locators.RENTAL_PERIOD_3_DAYS,
        }
        self.click_on_element(period_map[period_type])
    
    @allure.step('Выбрать цвет: {color_type}')
    def select_color(self, color_type):
        color_map = {
            'black': self.locators.COLOR_BLACK,
            'grey': self.locators.COLOR_GREY
        }
        self.click_on_element(color_map[color_type])

    @allure.step('Заполнить первую страницу формы')
    def fill_personal_info(self, user_data):
        self.fill_field(user_data['name'], self.locators.FIELD_NAME)
        self.fill_field(user_data['surname'], self.locators.FIELD_SURNAME)
        self.fill_field(user_data['address'], self.locators.FIELD_ADDRESS)
        self.input_field_station(user_data['station'])
        self.fill_field(user_data['phone'], self.locators.FIELD_PHONE)
        
        self.click_on_element_js(self.locators.BUTTON_NEXT)

    @allure.step('Заполнить вторую страницу формы')
    def fill_rental_info(self, user_data):
        self.fill_field(user_data['date'], self.locators.FIELD_DATE)
        self.click_on_element(self.locators.ACTIV_DATE)
        self.wait_for_element_invisible(self.locators.ACTIV_DATE)
    
        self.select_period(user_data['rental_period'])
        self.select_color(user_data['color'])
    
        if user_data.get('comment'):
            self.fill_field(user_data['comment'], self.locators.FIELD_COMMENT)
    
        order_button = self.wait_for_element_visible(self.locators.BUTTON_ORDER)
        if order_button.is_enabled():
            self.scroll_to_element(self.locators.BUTTON_ORDER)
            
            self.click_with_retry(self.locators.BUTTON_ORDER)
            
            self.confirm_order_modal()

    @allure.step('Подтвердить заказ в модальном окне')
    def confirm_order_modal(self):
        try:
            yes_button = self.wait_for_element_clickable(self.locators.BUTTON_YES)
            yes_button.click()
            self.wait_for_element_visible(self.locators.SUCCESS_BUTTON)
        except Exception:
            pass