from pages.login_page import LoginPage
from pages.workspace_page import WorkspacePage
from utils.config import BASE_URL, VALID_EMAIL, VALID_PASSWORD

def test_login_and_select_workspace(page):
    login = LoginPage(page)
    workspace = WorkspacePage(page)

    # Login
    login.open(BASE_URL)
    login.login(VALID_EMAIL, VALID_PASSWORD)

    # Wait for workspace screen
    workspace.wait_for_page()

    # Select workspace
    workspace.select_accounting()
    # Verify redirection to the correct workspace
    assert "https://accounting.pre.arbohq.com/" in page.url
