import pytest
from WEB.funnels.pr27nfhph.question_heigh_weight import QuestionHeightWeight

@pytest.fixture
def hw(page):
    hw_page = QuestionHeightWeight(page)
    hw_page.open_hw()
    return hw_page

def test_input_height_and_weight(hw):
    hw.input_height_and_weight()

def test_click_next_button(hw):
    hw.input_height_and_weight()
    hw.next_button_click()



