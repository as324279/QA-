from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

# 정렬-> 드롭다운 LOW TO HIGH
def test_sort(logged_in_driver):
    driver = logged_in_driver

    sort_dp = Select(driver.find_element(By.CLASS_NAME,"product_sort_container"))
    sort_dp.select_by_value("lohi")

    prices = driver.find_elements(By.CLASS_NAME,"inventory_item_price")
    prices_value = [float(p.text.replace("$","")) for p in prices]

    assert prices_value == sorted(prices_value), \
        f"[FAIL] no sorted : {prices_value}"