from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

USERNAME = "standard_user"
PASSWORD = "secret_sauce"


def test_login(driver):
    """TC_001: 정상 계정으로 로그인 시 상품 목록 페이지로 이동하는지 검증"""
    wait = WebDriverWait(driver, 10)

    # 1. saucedemo 접속
    driver.get("https://www.saucedemo.com/")

    # 2. 아이디/비번 입력창 대기 후 입력
    username_input = wait.until(EC.presence_of_element_located((By.ID, "user-name")))
    password_input = driver.find_element(By.ID, "password")

    username_input.send_keys(USERNAME)
    password_input.send_keys(PASSWORD)

    # 3. 로그인 버튼 클릭
    driver.find_element(By.ID, "login-button").click()

    # 4. 로그인 성공 검증 - 상품 목록 페이지로 이동했는지 확인
    wait.until(EC.url_contains("inventory.html"))

    inventory_title = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "title")))

    assert inventory_title.text == "Products", \
        f"[FAIL] 예상: 'Products' 타이틀 / 실제: '{inventory_title.text}'"

    print(f"[PASS] 로그인 성공 - 현재 URL: {driver.current_url}")