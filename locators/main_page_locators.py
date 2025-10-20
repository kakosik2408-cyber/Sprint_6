from selenium.webdriver.common.by import By

class MainPageLocators:
    """Локаторы главной страницы Яндекс.Самокат"""
    
    # Кнопки заказа
    ORDER_BUTTON_TOP = (By.CLASS_NAME, "Button_Button__ra12g")  # Верхняя кнопка
    ORDER_BUTTON_BOTTOM = (By.XPATH, '//button[contains(@class, "Button_Middle") and text()="Заказать"]')  # Нижняя кнопка
    
    # FAQ
    FAQ_SECTION = (By.XPATH, "//div[contains(@class, 'Home_FAQ')]")
    
    # Кнопки вопросов 
    QUESTION_0 = (By.ID, "accordion__heading-0")  # Кнопка вопроса 1
    QUESTION_1 = (By.ID, "accordion__heading-1")  # Кнопка вопроса 2  
    QUESTION_2 = (By.ID, "accordion__heading-2")  # Кнопка вопроса 3
    QUESTION_3 = (By.ID, "accordion__heading-3")  # Кнопка вопроса 4
    QUESTION_4 = (By.ID, "accordion__heading-4")  # Кнопка вопроса 5
    QUESTION_5 = (By.ID, "accordion__heading-5")  # Кнопка вопроса 6
    QUESTION_6 = (By.ID, "accordion__heading-6")  # Кнопка вопроса 7
    QUESTION_7 = (By.ID, "accordion__heading-7")  # Кнопка вопроса 8
    
    # Тексты ответов 
    ANSWER_0 = (By.ID, "accordion__panel-0")  # Текст ответа 1
    ANSWER_1 = (By.ID, "accordion__panel-1")  # Текст ответа 2
    ANSWER_2 = (By.ID, "accordion__panel-2")  # Текст ответа 3
    ANSWER_3 = (By.ID, "accordion__panel-3")  # Текст ответа 4
    ANSWER_4 = (By.ID, "accordion__panel-4")  # Текст ответа 5
    ANSWER_5 = (By.ID, "accordion__panel-5")  # Текст ответа 6
    ANSWER_6 = (By.ID, "accordion__panel-6")  # Текст ответа 7
    ANSWER_7 = (By.ID, "accordion__panel-7")  # Текст ответа 8
    
    # Списки 
    ALL_QUESTIONS = [QUESTION_0, QUESTION_1, QUESTION_2, QUESTION_3, 
                    QUESTION_4, QUESTION_5, QUESTION_6, QUESTION_7]
                    
    ALL_ANSWERS = [ANSWER_0, ANSWER_1, ANSWER_2, ANSWER_3,
                  ANSWER_4, ANSWER_5, ANSWER_6, ANSWER_7]
    
    # Логотипы
    YANDEX_LOGO = (By.XPATH, '//img[@alt="Yandex"]')    # Логотип Яндекса
    SCOOTER_LOGO = (By.XPATH, '//img[@alt="Scooter"]')  # Логотип Самоката

    # Куки
    COOKIE_BUTTON = (By.XPATH, "//button[text()='да все привыкли']")  # Кнопка принятия куки