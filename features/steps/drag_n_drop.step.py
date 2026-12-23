from behave import given, when, then

@given('I navigate to drag and drop page')
def step_navigate_to_dnd_page(context):
    context.page.goto('https://practice.expandtesting.com/drag-and-drop')

@when('I drag box A to box B')
def step_drag_box(context):
    source=context.page.locator('#column-a')
    des=context.page.locator('#column-b')
    source.drag_to(des)

@then('Box A header should change to B')
def step_box_A_header_change(context):
    header=context.page.locator('#column-a header').inner_text()
    assert 'B' in header


@given('I navigate to drag drop circles page')
def step_navigate_to_dnd_circle(context):
    context.page.goto('https://practice.expandtesting.com/drag-and-drop-circles')

@when('I drag red circle into target')
def step_drag_red_circle(context):
   src= context.page.locator('.red')
   des=context.page.locator('#target')
   src.drag_to(des)

@when('I drag green circle into target')
def step_drag_green_circle(context):
   src= context.page.locator('.green')
   des=context.page.locator('#target')
   src.drag_to(des)

@when('I drag blue circle into target')
def step_drag_blue_circle(context):
   src= context.page.locator('.blue')
   des=context.page.locator('#target')
   src.drag_to(des)

@then('All circles should be inside target box')
def step_all_inside_target(context):
    assert context.page.locator('#target .red').is_visible()
    assert context.page.locator('#target .green').is_visible()
    assert context.page.locator('#target .blue').is_visible()

