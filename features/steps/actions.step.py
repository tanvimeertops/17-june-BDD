from behave import given, when, then

@given('I navigate to the hover page')
def step_navigate_hover_page(context):
    context.page.goto("https://practice.expandtesting.com/hovers")


@when('I hover over user 1')
def step_hover_over_page(context):
    context.page.get_by_test_id("img-user-1").hover()

@then('I should see the user name')
def step_see_username(context):
    header=context.page.get_by_role("heading", name="name: user1").text_content()
    assert "user1" in header



@given('I navigate to the context menu page')
def step_navigate_alert_page(context):
    context.page.goto('https://practice.expandtesting.com/context-menu')


@when('I right click on the box')
def step_right_click(context):
    context.page.once(
        "dialog", 
        lambda dialog:(
        setattr(context,"alerg_message",dialog.message), 
        dialog.accept()
        ))
    context.page.locator("#hot-spot").click(button="right")
    print(f"alert message :{context.alerg_message}")
    
@then('I should see the context menu alert')
def step_alert_message(context):
    assert "You selected a context menu" in context.alerg_message


@given('I navigate to the dropdown page')
def step_navigate_dropdown(context):
    context.page.goto("https://practice.expandtesting.com/dropdown")

@when('I select option from dropdown')
def step_select_dropdown(context):
    context.page.locator("#dropdown").select_option("1")

@then('option should be selected')
def step_verify_option(context):
    drop_down=context.page.locator("#dropdown").select_option("1")
    assert "1" in drop_down
