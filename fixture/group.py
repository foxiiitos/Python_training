from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from model.group import Group
from selenium.common.exceptions import StaleElementReferenceException

class GroupHelper:
    def __init__(self, app):
        self.app = app
        self.group_cache = None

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
        self.change_field_value("group_name", group.name)
        self.change_field_value("group_header", group.header)
        self.change_field_value("group_footer", group.footer)


    def create(self, group):
        self.open_group_creation_form()
        self.fill_group_form(group)
        self.submit_group_form("submit")

    def delete_first_group(self):
        self.delete_group_by_index(0)


    def delete_group_by_index(self, index):
        self.open_groups_page()
        self.select_group_by_index(index)
        self.submit_group_form("delete")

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
        WebDriverWait(wd, 10).until(
            EC.visibility_of_element_located((By.NAME, "new"))
        )


    def modify_first_group(self, new_group_data):
        self.modify_group_by_index(0, new_group_data)


    def modify_group_by_index(self, index, new_group_data):
        self.open_edit_form(index)
        self.fill_group_form(new_group_data)
        self.submit_group_form("update")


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
        self.submit_group_form("update")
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
        wait = WebDriverWait(wd, 10)
        if not (
                len(wd.find_elements(By.NAME, "group_name")) > 0
                and len(wd.find_elements(By.NAME, "submit")) > 0
        ):
            self.open_groups_page()
            wait.until(
                EC.element_to_be_clickable((By.NAME, "new"))
            ).click()
        wait.until(
            EC.visibility_of_element_located((By.NAME, "group_name"))
        )
        wait.until(
            EC.element_to_be_clickable((By.NAME, "submit"))
        )


    def get_group_list(self):
        if self.group_cache is None:
            wd = self.app.wd
            self.open_groups_page()

            WebDriverWait(wd, 10, ignored_exceptions=(
                StaleElementReferenceException,
            )).until(self.read_group_list)

        return list(self.group_cache)

    def read_group_list(self, wd):
        if not wd.find_elements(By.NAME, "new"):
            return False

        groups = []
        for element in wd.find_elements(By.CSS_SELECTOR, "span.group"):
            text = element.text
            id = element.find_element(By.NAME, "selected[]").get_attribute("value")
            groups.append(Group(name=text, id=id))

        self.group_cache = groups
        return True

    def submit_group_form(self, button_name):
        wd = self.app.wd
        wait = WebDriverWait(wd, 10)

        button = wait.until(
            EC.element_to_be_clickable((By.NAME, button_name))
        )
        self.group_cache = None
        button.click()

        wait.until(EC.staleness_of(button))
        self.return_to_groups_page()