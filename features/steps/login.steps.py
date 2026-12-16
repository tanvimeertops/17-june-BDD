from behave import given, when, then
from playwright.sync_api import sync_playwright, expect


@given('user is on saas login page')
def step_open_login_page(context):
   
    context.page.goto("https://www.saucedemo.com/")


@when('user enters username')
def step_enter_username(context):
    context.page.locator('#user-name').fill("standard_user")


@when('user enters password')
def step_enter_password(context):
    context.page.locator('#password').fill("secret_sauce")


@when('user clicks login button')
def step_click_login(context):
    context.page.locator('#login-button').click()


@then('user should be logged in successfully')
def step_verify_login_success(context):
    
        expect(context.page).to_have_url("https://www.saucedemo.com/inventory.html")
    
       

@then('user should see username required error')
def step_username_required(context):
    error=context.page.locator("[data-test=\"error\"]").text_content()
    assert "Username" in error
    
    
@then('user should see password required error')
def step_password_required(context):
    error=context.page.locator("[data-test=\"error\"]").text_content()
    assert "Password" in error
   