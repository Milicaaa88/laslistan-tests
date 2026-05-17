import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

BASE_URL = "https://tap-ht25-testverktyg.github.io/exam/"
DEFAULT_TIMEOUT_MS = 10000


def before_all(context):
    context.playwright = sync_playwright().start()
    context.browser = context.playwright.chromium.launch(headless=True)


def before_scenario(context, scenario):
    context.page = context.browser.new_page()
    context.page.set_default_timeout(DEFAULT_TIMEOUT_MS)
    context.base_url = BASE_URL


def after_scenario(context, scenario):
    if context.page:
        context.page.close()


def after_all(context):
    if context.browser:
        context.browser.close()
    if context.playwright:
        context.playwright.stop()
