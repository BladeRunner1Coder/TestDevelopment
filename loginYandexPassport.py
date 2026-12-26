from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import os
from dotenv import load_dotenv
from selenium.webdriver.chrome.options import Options


def login_yandex_passport():
    url = "https://passport.yandex.ru/auth/"
    load_dotenv()
    mail = os.getenv("MAIL")
    password = os.getenv("PASS")
    profile_path = os.path.abspath("./yandex_chrome_profile")
    options = Options()
    options.add_argument(f"--user-data-dir={profile_path}")
    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 60)

    try:
        driver.get(url)

        try:
            WebDriverWait(driver, 5).until(EC.url_contains("id.yandex"))
            return "Already logged in!"
        except TimeoutException:
            pass

        try:
            suggested_mail = WebDriverWait(driver, 5).until(
                EC.visibility_of_element_located(
                    (By.CSS_SELECTOR, "div.AuthListReturnBtn-wrapper")
                )
            )
            suggested_mail.click()
        except TimeoutException:
            pass

        try:
            another_account_button = WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, '[data-testid="suggest-list-login-another"]')
                )
            )
            another_account_button.click()
        except TimeoutException:
            pass

        login_input = WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, 'input[placeholder="Username or email"]'))
        )

        login_input.send_keys(Keys.CONTROL + "a")
        login_input.send_keys(Keys.BACKSPACE)
        login_input.send_keys(mail)

        next_button1 = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-testid="add-user-next"]')))
        next_button1.click()

        password_input = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'input[placeholder="Password"]')))
        password_input.send_keys(password)

        next_button2 = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-testid="password-next"]')))
        next_button2.click()

        try:
            later_button = WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-testid="webauthn-reg-later-button"]')))
            later_button.click()
        except TimeoutException:
            pass

        wait.until(EC.url_contains("id.yandex"))
        current_url = driver.current_url

        try:
            close_button = WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-testid="close"]')))
            close_button.click()
        except TimeoutException:
            pass

        return f"Logged in successfully! Current URL: {current_url}"

    finally:
        driver.quit()


if __name__ == "__main__":
    print(login_yandex_passport())