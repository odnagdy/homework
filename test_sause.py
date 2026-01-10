from selene import browser, be, have

def test_selector():
    browser.open("https://www.saucedemo.com/")
    browser.element(".login_logo").should(have.text("Swag Labs"))

def test_autorize_good():
    browser.element("#user-name").type("standard_user")
    browser.element("#password").type("secret_sauce")
    browser.element("#login-button").click()
    browser.element(".title").should(have.text('Products'))


