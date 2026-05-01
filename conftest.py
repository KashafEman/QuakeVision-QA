import pytest
from selenium import webdriver

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get("https://quake-vision-frontend.vercel.app/")  
    driver.maximize_window()
    yield driver
    driver.quit()