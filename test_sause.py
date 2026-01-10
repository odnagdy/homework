from selene import browser, be, have

def test_selector():
    browser.open("https://www.saucedemo.com/")
    browser.element(".login_logo").should(have.text("Swag Labs"))

print("А это изменение из главной ветки master")



