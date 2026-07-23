from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from conftest import login

# 잘못된 ui 일부러 생성 시키기.

def test_ui(driver):
    login(driver, "problem_user","secret_sauce")
    images = driver.find_elements(By.CLASS_NAME, "inventory_item_img")
    sc_images = set(img.find_elements(By.TAG_NAME,"img").get_attribute("sc_images")for img in images)
    assert len(sc_images) == 1
