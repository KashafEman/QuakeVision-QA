from Pages.Landing_Page import LandingPage
import time

def test_contact_form_valid(driver):
    page = LandingPage(driver)

    page.enter_email("test@example.com")
    page.enter_message("This is a test message")
    page.click_submit()

    time.sleep(3)

    success = page.get_success_message()

    assert success != "", " Success message not displayed"