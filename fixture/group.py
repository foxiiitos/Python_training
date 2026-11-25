

from selenium.webdriver.common.by import By

class GroupHelper:
    def __init__(self, app):
        self.app = app

    def open_groups_page(self):
        wd = self.app.wd
        wd.find_element(By.LINK_TEXT, "groups").click()
        wd.get("http://localhost/addressbook/group.php")


    def fill_group_form(self, group):
        wd = self.app.wd

        group_fields = {
            "group_name": group.name,
            "group_header": group.header,
            "group_footer": group.footer,
        }

        for name, value in group_fields.items():
            field = wd.find_element(By.NAME, name)
            field.click()
            field.clear()
            field.send_keys(value)


    def create(self, group):
        wd = self.app.wd
        self.open_groups_page()
        # init group creation
        wd.find_element(By.NAME, "new").click()
        # fill group form
        self.fill_group_form(group)
        # submit group creation
        wd.find_element(By.NAME, "submit").click()
        self.return_to_groups_page()

    def delete_first_group(self):
        wd = self.app.wd
        self.open_groups_page()
        # select first group
        wd.find_element(By.NAME, "selected[]").click()
        # submit deletion
        wd.find_element(By.NAME, "delete").click()
        self.return_to_groups_page()


    def return_to_groups_page(self):
        wd = self.app.wd
        wd.find_element(By.LINK_TEXT, "group page").click()


    def edit(self, group):
        wd = self.app.wd
        self.open_groups_page()
        wd.find_element(By.NAME, "selected[]").click()
        wd.find_element(By.NAME, "edit").click()
        self.fill_group_form(group)
        wd.find_element(By.NAME, "update").click()
        self.return_to_groups_page()

