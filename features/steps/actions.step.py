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