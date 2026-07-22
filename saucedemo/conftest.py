import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

USERNAME = "standard_user"
PASSWORD = "secret_sauce"


@pytest.fixture
def driver():
    """브라우저를 켜고, 테스트가 끝나면 자동으로 닫아주는 fixture"""
    options = webdriver.ChromeOptions()
    options.add_experimental_option("detach", True)
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    drv = webdriver.Chrome(options=options)
    drv.maximize_window()

    yield drv  # 여기까지가 테스트 실행 전 준비

    # detach=True 옵션 덕분에 여기서 quit()을 호출하지 않아도
    # (혹은 호출해도) 브라우저 창은 계속 열려있음. 창을 유지하고 싶어서 quit()은 생략.


@pytest.fixture
def logged_in_driver(driver):
    """이미 로그인까지 완료된 상태의 driver가 필요한 테스트(카트, 로그아웃 등)용 fixture"""
    wait = WebDriverWait(driver, 10)

    driver.get("https://www.saucedemo.com/")

    username_input = wait.until(EC.presence_of_element_located((By.ID, "user-name")))
    password_input = driver.find_element(By.ID, "password")

    username_input.send_keys(USERNAME)
    password_input.send_keys(PASSWORD)
    driver.find_element(By.ID, "login-button").click()

    wait.until(EC.url_contains("inventory.html"))

    return driver