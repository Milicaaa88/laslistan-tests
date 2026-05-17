from behave import given, when, then
from playwright.sync_api import expect


@given("I open Läslistan")
def step_open_laslistan(context):
    context.page.goto(context.base_url)


@given("I am on the catalog page")
def step_on_catalog(context):
    context.page.goto(context.base_url)
    expect(context.page.get_by_text("Välj dina favoriter")).to_be_visible()


NAV_TEST_IDS = {
    "Katalog": "catalog",
    "Lägg till bok": "add-book",
    "Mina böcker": "favorites",
}


@when('I click the "{link_name}" navigation link')
def step_click_nav(context, link_name):
    context.page.get_by_test_id(NAV_TEST_IDS[link_name]).click()


@then('I see the catalog intro text')
def step_see_catalog_intro(context):
    expect(context.page.get_by_text("Välj dina favoriter")).to_be_visible()


@then('I see the add book form')
def step_see_add_form(context):
    expect(context.page.get_by_text("Titel", exact=True)).to_be_visible()
    expect(context.page.get_by_role("button", name="Lägg till ny bok")).to_be_visible()


@then('I see the empty favorites message')
def step_see_empty_favorites(context):
    expect(
        context.page.get_by_text(
            "När du valt, kommer dina favoritböcker att visas här."
        )
    ).to_be_visible()


@then('I see the favorites heading')
def step_see_favorites_heading(context):
    expect(context.page.get_by_text("Dina favoriter:")).to_be_visible()
