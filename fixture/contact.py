from selenium.webdriver.common.by import By
from urllib3 import fields


class ContactHelper:
    def __init__(self, app):
        self.app = app

    def fill_contact_form(self, contact):
        wd = self.app.wd

        contact_fields = {
            "firstname": contact.firstname,
            "middlename": contact.middlename,
            "lastname": contact.lastname,
            "address":contact.address,
            "mobile": contact.mobile, }

        for name, value in contact_fields.items():
            field = wd.find_element(By.NAME, name)
            field.click()
            field.clear()
            field.send_keys(value)


    def create(self, contact):
        wd = self.app.wd
        # init new contact creation
        wd.find_element(By.LINK_TEXT, "add new").click()
        # fill contact form
        self.fill_contact_form(contact)
        # submit contact creation
        wd.find_element(By.XPATH, "//div[@id='content']/form/input[19]").click()
        self.app.navigation.return_to_home_page()


    def delete_first_contact(self):
        wd = self.app.wd
        # select first contact
        wd.find_element(By.NAME, "selected[]").click()
        # submit deletion
        wd.find_element(By.NAME, "delete").click()
        self.app.navigation.return_to_home_page()


    def edit(self, contact):
        wd = self.app.wd
        wd.find_element(By.XPATH, "//img[@alt='Edit']").click()
        self.fill_contact_form(contact)
        wd.find_element(By.NAME, "update").click()
        self.app.navigation.return_to_home_page()
