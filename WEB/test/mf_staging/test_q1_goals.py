import pytest
from WEB.funnels.mf_staging.q1_goals import Q1_goals


@pytest.fixture
def q1(page):
    """Фикстура: создаёт объект Q1 и открывает страницу вопроса"""
    question1 = Q1_goals(page)
    question1.open_q1()
    return question1

def test_click_all_of_the_above(q1):
    """Тест: выбираем вариант 'All of the above' и кликаем Next"""
    q1.choice_all_the_above()