from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from model.group import Group

class GroupHelper:
    def __init__(self, app):
        self.app = app

    def open_groups_page(self):
        wd = self.app.wd
        if not (wd.current_url.endswith("/group.php") and len(wd.find_elements(By.NAME, "new")) > 0):
            wd.find_element(By.LINK_TEXT, "groups").click()

    def change_field_value(self, field_name, text):
        wd = self.app.wd
        if text is not None:
            wd.find_element(By.NAME, field_name).click()
            wd.find_element(By.NAME, field_name).clear()
            wd.find_element(By.NAME, field_name).send_keys(text)


    def fill_group_form(self, group):
        wd = self.app.wd
        self.change_field_value("group_name", group.name)
        self.change_field_value("group_header", group.header)
        self.change_field_value("group_footer", group.footer)


    def create(self, group):
        wd = self.app.wd
        self.open_group_creation_form()
        # fill group form
        self.fill_group_form(group)
        # submit group creation
        wd.find_element(By.NAME, "submit").click()
        self.return_to_groups_page()
        self.group_cache = None

    def delete_first_group(self):
        self.delete_group_by_index(0)

    def delete_group_by_index(self, index):
        wd = self.app.wd
        self.open_groups_page()
        self.select_group_by_index(index)
        # submit deletion
        wd.find_element(By.NAME, "delete").click()
        self.return_to_groups_page()
        self.group_cache = None

    def select_group_by_index(self, index):
        wd = self.app.wd
        wd.find_elements(By.NAME, "selected[]")[index].click()


    def select_first_group(self):
        self.select_group_by_index(0)

    def return_to_groups_page(self):
        wd = self.app.wd
        if not (
                wd.current_url.endswith("/group.php")
                and len(wd.find_elements(By.NAME, "new")) > 0
        ):
            wd.get("http://localhost/addressbook/group.php")


    def modify_first_group(self, new_group_data):
        self.modify_group_by_index(0, new_group_data)


    def modify_group_by_index(self, index, new_group_data):
        wd = self.app.wd
        self.open_edit_form(index)
        self.fill_group_form(new_group_data)
        wd.find_element(By.NAME, "update").click()
        self.return_to_groups_page()
        self.group_cache = None


    def count(self):
        wd = self.app.wd
        self.open_groups_page()
        return len(wd.find_elements(By.NAME, "selected[]"))

    def get_field_value(self, field_name):
        wd = self.app.wd
        self.open_edit_form()
        field = WebDriverWait(wd, 10).until(
            EC.presence_of_element_located((By.NAME, field_name))
        )
        value = field.get_attribute("value")
        wd.find_element(By.NAME, "update").click()
        self.return_to_groups_page()
        return value

    def open_edit_form(self, index=0):
        wd = self.app.wd
        self.open_groups_page()
        self.select_group_by_index(index)
        wd.find_element(By.NAME, "edit").click()
        WebDriverWait(wd, 10).until(
            EC.presence_of_element_located((By.NAME, "group_name"))
        )

    def open_group_creation_form(self):
        wd = self.app.wd
        if not (
                len(wd.find_elements(By.NAME, "group_name")) > 0
                and len(wd.find_elements(By.NAME, "submit")) > 0
        ):
            self.open_groups_page()
            wd.find_element(By.NAME, "new").click()


    group_cache = None

    def get_group_list(self):
        if self.group_cache is None:
            wd = self.app.wd
            self.open_groups_page()
            self.group_cache = []
            for element in wd.find_elements(By.CSS_SELECTOR, "span.group"):
                text = element.text
                id = element.find_element(By.NAME, "selected[]").get_attribute("value")
                self.group_cache.append(Group(name=text, id=id))

        return list(self.group_cache)

