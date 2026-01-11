
class LoginPage:
    def __init__(self, page):
        self.page = page

        self.email_input = "input#Email"
        self.password_input = "input#Password"
        self.sign_in_btn = 'button:has-text("Sign in")'
        self.remember_me_checkbox = 'mat-checkbox:has-text("Remember Me") input'
        self.forgot_password_link = 'a[href="/forgot-password"]'
        self.google_login_btn = 'button:has-text("Sign in with Google")'
        self.microsoft_login_btn = 'button:has-text("Sign in with Microsoft")'

    def open(self, url):
        self.page.goto(url)

    def login(self, email, password, remember_me=False):
        self.page.fill(self.email_input, email)
        self.page.fill(self.password_input, password)
        if remember_me:
            self.page.check(self.remember_me_checkbox)
        self.page.click(self.sign_in_btn)
