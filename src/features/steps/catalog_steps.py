import re

from behave import when, then
from playwright.sync_api import expect


def _book_entry(page, title: str):
    return page.locator(".catalog .book").filter(has_text=f'"{title}"').first


def _favorite_star(page, title: str):
    return page.get_by_test_id(f"star-{title}")


@when('I favorite the book "{title}" in the catalog')
def step_favorite_book(context, title):
    _favorite_star(context.page, title).click()


@when('I unfavorite the book "{title}" in the catalog')
def step_unfavorite_book(context, title):
    _favorite_star(context.page, title).click()


@then('the book "{title}" is visible in the catalog')
def step_book_visible_in_catalog(context, title):
    expect(_book_entry(context.page, title)).to_be_visible()


@then('the book "{title}" is marked as favorite in the catalog')
def step_book_marked_favorite(context, title):
    expect(_favorite_star(context.page, title)).to_have_class(re.compile(r"\bselected\b"))


@then('the book "{title}" is not marked as favorite in the catalog')
def step_book_not_marked_favorite(context, title):
    expect(_favorite_star(context.page, title)).not_to_have_class(re.compile(r"\bselected\b"))
