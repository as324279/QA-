import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

ID = "standard_user"
PW = "secret_sauce"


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


def login(driver, username, password):
    wait = WebDriverWait(driver, 10)
    driver.get("https://www.saucedemo.com/")

    ID_input = wait.until(EC.presence_of_element_located((By.ID, "user-name")))
    PW_input = driver.find_element(By.ID, "password")

    ID_input.send_keys(username)
    PW_input.send_keys(password)
    driver.find_element(By.ID, "login-button").click()

    return driver


@pytest.fixture
def logged_in_driver(driver):
    """standard_user로 로그인 완료된 driver (카트, 로그아웃 테스트용)"""
    wait = WebDriverWait(driver, 10)
    login(driver, ID, PW)
    wait.until(EC.url_contains("inventory.html"))
    return driver


