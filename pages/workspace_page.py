class WorkspacePage:
    def __init__(self, page):
        self.page = page

        self.heading = 'text=Choose your workspace'
        self.accounting_btn = 'button:has-text("Accounting")'
        self.tax_btn = 'button:has-text("Tax")'
        self.fpa_btn = 'button:has-text("FP&A")'

    def wait_for_page(self):
        self.page.wait_for_selector(self.heading, timeout=15000)

    def select_accounting(self):
        self.page.click(self.accounting_btn)

    def select_tax(self):
        self.page.click(self.tax_btn)

    def select_fpa(self):
        self.page.click(self.fpa_btn)
