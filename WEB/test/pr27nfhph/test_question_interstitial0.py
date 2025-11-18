import pytest
from WEB.funnels.pr27nfhph.question_interstitial0 import QuestionInterstitial0

@pytest.fixture
def question_inter0(page):
    inter = QuestionInterstitial0(page)
    inter.open_interstitial0()
    return inter

def test_next_button_click(question_inter0):
    question_inter0.next_button_click()