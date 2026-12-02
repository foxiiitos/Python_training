from selenium.webdriver.common.by import By


class NavigationHelper:
    def __init__(self, app):
        self.app = app

    def return_to_home_page(self):
        wd = self.app.wd
        if not (
                wd.current_url.endswith("/index.php")
                and len(wd.find_elements(By.LINK_TEXT, "new")) > 0
        ):
                wd.get("http://localhost/addressbook/index.php")

    def open_home_page(self):
        wd = self.app.wd
        if not (
                wd.current_url.endswith("/index.php")
                and len(wd.find_elements(By.LINK_TEXT, "add new")) > 0
        ):
            wd.get("http://localhost/addressbook/index.php")