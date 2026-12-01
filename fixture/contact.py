from selenium.webdriver.common.by import By


class ContactHelper:
    def __init__(self, app):
        self.app = app

    def change_field_value(self, field_name, text):
        wd = self.app.wd
        if text is not None:
            wd.find_element(By.NAME, field_name).click()
            wd.find_element(By.NAME, field_name).clear()
            wd.find_element(By.NAME, field_name).send_keys(text)

    def fill_contact_form(self, contact):
        wd = self.app.wd
        self.change_field_value("firstname", contact.firstname)
        self.change_field_value("middlename", contact.middlename)
        self.change_field_value("lastname", contact.lastname)
        self.change_field_value("address", contact.address)
        self.change_field_value("mobile" ,contact.mobile)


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

    def modify_first_contact(self, new_contact_data):
        wd = self.app.wd
        self.select_first_contact()
        self.fill_contact_form(new_contact_data)
        wd.find_element(By.NAME, "update").click()
        self.app.navigation.return_to_home_page()

    def select_first_contact(self):
        wd = self.app.wd
        wd.find_element(By.XPATH, "//img[@alt='Edit']").click()

    def count(self):
        wd = self.app.wd
        return len(wd.find_elements(By.NAME, "selected[]"))

    def get_field_value(self, field_name):
        wd = self.app.wd
        self.select_first_contact()
        value = wd.find_element(By.NAME, field_name).get_attribute("value")
        wd.find_element(By.NAME, "update").click()
        self.app.navigation.return_to_home_page()
        return value


