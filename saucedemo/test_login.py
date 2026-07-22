from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# 테스트 데이터
USERNAME = "standard_user"
PASSWORD = "secret_sauce"

# 브라우저 옵션 (스크립트 종료 후에도 창 유지)
options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)
options.add_experimental_option("prefs", {
    "credentials_enable_service": False,
    "profile.password_manager_enabled": False,
    "profile.password_manager_leak_detection": False,
})
driver = webdriver.Chrome(options=options)
driver.maximize_window()

wait = WebDriverWait(driver, 10)  # 최대 10초까지 대기

try:
    # 1. saucedemo 접속
    driver.get("https://www.saucedemo.com/")

    # 2. 아이디/비번 입력창 대기 후 입력
    username_input = wait.until(
        EC.presence_of_element_located((By.ID, "user-name"))
    )
    password_input = driver.find_element(By.ID, "password")

    username_input.send_keys(USERNAME)
    password_input.send_keys(PASSWORD)

    # 3. 로그인 버튼 클릭
    login_button = driver.find_element(By.ID, "login-button")
    login_button.click()

    # 4. 로그인 성공 검증 - 상품 목록 페이지로 이동했는지 확인
    wait.until(EC.url_contains("inventory.html"))

    inventory_title = wait.until(
        EC.presence_of_element_located((By.CLASS_NAME, "title"))
    )

    assert inventory_title.text == "Products", \
        f"[FAIL] 예상: 'Products' 타이틀 / 실제: '{inventory_title.text}'"

    print(f"[PASS] 로그인 성공 - 현재 URL: {driver.current_url}")

    #5. 로그인 성공후 아무거나 카트에 담기

    cart = driver.find_element(By.ID,"add-to-cart-sauce-labs-backpack")
    cart.click()

    cart_badge = wait.until(
    EC.presence_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))
)
    assert cart_badge.text == "1", \
    f"[FAIL] 예상: 카트에 1개 / 실제: '{cart_badge.text}'"

    print(f"[PASS] 카트 담기 성공 - 뱃지 숫자: {cart_badge.text}")

    # 6. 로그아웃 버튼 누르기.
    menu = driver.find_element(By.ID,"react-burger-menu-btn")
    menu.click()

    logout = wait.until(
        EC.element_to_be_clickable((By.ID,"logout_sidebar_link"))
    )
    logout.click()
    #driver.save_screenshot("after_logout_click.png")  # 로그아웃 클릭 직후 화면 저장


except AssertionError as e:
    print(e)
except Exception as e:
    print(f"[ERROR] 테스트 실행 중 예외 발생: {e}")
finally:
    pass  # detach 옵션 덕분에 브라우저는 계속 열려있음