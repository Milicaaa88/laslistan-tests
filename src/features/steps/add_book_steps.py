from behave import when


@when('I add a book with title "{title}" and author "{author}"')
def step_add_book(context, title, author):
    page = context.page
    page.get_by_test_id("add-input-title").fill(title)
    page.get_by_test_id("add-input-author").fill(author)
    page.get_by_test_id("add-submit").click()
    context.last_added_title = title
