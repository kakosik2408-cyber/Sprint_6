from pages.main_page import MainPage
from data.data import FAQData
import pytest
import allure

class TestFAQ:
    
    @allure.title('Проверка раскрытия ответа в разделе вопросов')
    @allure.description('При нажатии на каждый вопрос отображается соответствующий текст ответа')
    @pytest.mark.parametrize('question_index', range(FAQData.QUESTIONS_COUNT))
    def test_each_faq_question_displays_answer(self, driver, question_index):
        faq_page = MainPage(driver)
        
        with allure.step('Открываем главную страницу приложения'):
            faq_page.go_to_site()
        
        with allure.step(f'Нажимаем на вопрос номер {question_index + 1}'):
            faq_page.click_question(question_index)
        
        with allure.step('Считываем текст появившегося ответа'):
            actual_answer = faq_page.get_answer_text(question_index)
        
        with allure.step('Сравниваем с ожидаемым текстом ответа'):
            expected_answer = FAQData.EXPECTED_ANSWERS[question_index]
            assert actual_answer == expected_answer