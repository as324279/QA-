from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_add_to_cart(logged_in_driver):
    """TC_002: 로그인 후 상품을 장바구니에 담으면 뱃지 숫자가 올라가는지 검증"""
    driver = logged_in_driver
    wait = WebDriverWait(driver, 10)

    # 5. 아무 상품이나 카트에 담기
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()

    cart_badge = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "shopping_cart_badge")))

    assert cart_badge.text == "1", \
        f"[FAIL] 예상: 카트에 1개 / 실제: '{cart_badge.text}'"

    print(f"[PASS] 카트 담기 성공 - 뱃지 숫자: {cart_badge.text}")