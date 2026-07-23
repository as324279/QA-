from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from conftest import login

# 로그인 예외 케이스
def test_locked_out_user(driver):
    login(driver, "locked_out_user", "secret_sauce")

    error_message = driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
    assert "locked out" in error_message.lower()