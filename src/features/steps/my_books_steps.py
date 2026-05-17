from behave import then
from playwright.sync_api import expect


@then('the book "{title}" is listed under my books')
def step_book_in_my_books(context, title):
    expect(context.page.get_by_text(title, exact=True)).to_be_visible()


@then('the book "{title}" is not listed under my books')
def step_book_not_in_my_books(context, title):
    expect(context.page.get_by_text(title, exact=True)).not_to_be_visible()
