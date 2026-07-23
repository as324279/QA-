from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from conftest import login

ID = "standard_user"
PW = "secret_sauce"


def test_login(driver):
    wait = WebDriverWait(driver, 10)
    login(driver, ID,PW)

    # 4. 로그인 성공 검증 - 상품 목록 페이지로 이동했는지 확인
    wait.until(EC.url_contains("inventory.html"))

    inventory_title = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "title")))

    assert inventory_title.text == "Products", \
        f"[FAIL] 예상: 'Products' 타이틀 / 실제: '{inventory_title.text}'"

    print(f"[PASS] 로그인 성공 - 현재 URL: {driver.current_url}")