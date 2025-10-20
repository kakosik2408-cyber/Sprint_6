from selenium.webdriver.common.by import By

class OrderPageLocators:
    """Локаторы для тестирования заказа самоката"""
    
    # Первая страница формы
    FIELD_NAME = (By.XPATH, '//input[@placeholder="* Имя"]')
    FIELD_SURNAME = (By.XPATH, '//input[@placeholder="* Фамилия"]')
    FIELD_ADDRESS = (By.XPATH, '//input[@placeholder="* Адрес: куда привезти заказ"]')
    FIELD_STATION = (By.XPATH, '//input[@placeholder="* Станция метро"]')
    FIELD_PHONE = (By.XPATH, '//input[@placeholder="* Телефон: на него позвонит курьер"]')
    BUTTON_NEXT = (By.XPATH, '//button[text()="Далее"]')
    
    # Вторая страница формы
    FIELD_DATE = (By.XPATH, '//input[@placeholder="* Когда привезти самокат"]')
    ACTIV_DATE = (By.XPATH, '//div[contains(@class, "react-datepicker__day--selected")]')
    RENTAL_PERIOD_FIELD = (By.XPATH, '//div[text()="* Срок аренды"]')
    RENTAL_PERIOD_1_DAY = (By.XPATH, '//div[text()="сутки"]')
    RENTAL_PERIOD_3_DAYS = (By.XPATH, '//div[text()="трое суток"]')
    COLOR_BLACK = (By.ID, 'black')
    COLOR_GREY = (By.ID, 'grey')
    FIELD_COMMENT = (By.XPATH, '//input[@placeholder="Комментарий для курьера"]')
    BUTTON_ORDER = (By.XPATH, '//div[contains(@class, "Order_Buttons")]//button[text()="Заказать"]')
    
    # Подтверждение заказа
    BUTTON_YES = (By.XPATH, '//button[text()="Да"]')
    SUCCESS_BUTTON = (By.XPATH, '//div[contains(@class, "Order_ModalHeader")]')

    # Станции метро 
    @staticmethod
    def get_station_locator(station_name):
        return (By.XPATH, f'//div[text()="{station_name}"]')