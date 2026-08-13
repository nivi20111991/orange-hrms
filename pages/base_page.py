from playwright.sync_api import Page


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def input_by_label(self, label_text: str):
        """OrangeHRM inputs aren't associated to <label> via `for`/`id`,
        so we scope to the input inside the same field group as the label text."""
        return self.page.locator(
            f"div.oxd-input-group:has(label:text-is('{label_text}')) input"
        )
