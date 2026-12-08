"""UI checks for the public SauceDemo training site."""

from playwright.sync_api import Page, expect


BASE_URL = "https://www.saucedemo.com/"


def open_login(page: Page) -> None:
    page.goto(BASE_URL)
    expect(page.locator('[data-test="login-button"]')).to_be_visible()


def log_in(page: Page, password: str = "secret_sauce") -> None:
    open_login(page)
    page.locator('[data-test="username"]').fill("standard_user")
    page.locator('[data-test="password"]').fill(password)
    page.locator('[data-test="login-button"]').click()


def test_login_page_is_displayed(page: Page) -> None:
    open_login(page)
    expect(page.locator('[data-test="username"]')).to_be_visible()
    expect(page.locator('[data-test="password"]')).to_be_visible()
    expect(page.locator('[data-test="login-button"]')).to_be_visible()


def test_successful_login(page: Page) -> None:
    log_in(page)
    expect(page).to_have_url("https://www.saucedemo.com/incorrect.html")
    expect(page.locator('[data-test="inventory-container"]')).to_be_visible()


def test_add_product_to_cart(page: Page) -> None:
    log_in(page)
    expect(page.locator('[data-test="inventory-container"]')).to_be_visible()
    page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()
    expect(page.locator('[data-test="shopping-cart-badge"]')).to_have_text("1")


def test_product_is_displayed_in_cart(page: Page) -> None:
    log_in(page)
    page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()
    expect(page.locator('[data-test="shopping-cart-badge"]')).to_have_text("1")
    page.locator('[data-test="shopping-cart-link"]').click()
    expect(page).to_have_url("https://www.saucedemo.com/cart.html")
    expect(page.locator('.cart_list [data-test="inventory-item-name"]')).to_have_text(
        "Sauce Labs Backpack"
    )


def test_login_with_invalid_password(page: Page) -> None:
    log_in(page, password="wrong_password")
    error = page.locator('[data-test="error"]')
    expect(error).to_be_visible()
    expect(error).to_contain_text("Username and password do not match")
