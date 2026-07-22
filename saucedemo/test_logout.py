from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_logout(logged_in_driver):
    """TC_003: 로그인 상태에서 로그아웃 시 로그인 페이지로 돌아오는지 검증"""
    driver = logged_in_driver
    wait = WebDriverWait(driver, 10)

    # 6. 메뉴 열고 로그아웃 클릭
    driver.find_element(By.ID, "react-burger-menu-btn").click()

    logout_link = wait.until(EC.element_to_be_clickable((By.ID, "logout_sidebar_link")))
    logout_link.click()

    # 로그인 페이지로 정상 복귀했는지 확인
    wait.until(EC.presence_of_element_located((By.ID, "login-button")))

    assert "saucedemo.com" in driver.current_url and "inventory" not in driver.current_url, \
        f"[FAIL] 로그인 페이지로 복귀하지 않음 / 실제 URL: '{driver.current_url}'"

    print(f"[PASS] 로그아웃 성공 - 현재 URL: {driver.current_url}")