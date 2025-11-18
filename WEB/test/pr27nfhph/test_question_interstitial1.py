import pytest
from WEB.funnels.pr27nfhph.question_interstitial1 import QuestionInterstitial1

@pytest.fixture
def question_inter1(page):
    inter = QuestionInterstitial1(page)
    inter.open_interstitial1()
    return inter

def test_next_button_click(question_inter1):
    question_inter1.next_button_click()