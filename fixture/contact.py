from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from model.contact import Contact
import re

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
        self.change_field_value("home", contact.homephone)
        self.change_field_value("mobile", contact.mobilephone)
        self.change_field_value("work", contact.workphone)
        self.change_field_value("email", contact.email)
        self.change_field_value("email2", contact.email2)
        self.change_field_value("email3", contact.email3)


    def create(self, contact):
        wd = self.app.wd
        # init new contact creation
        wd.find_element(By.LINK_TEXT, "add new").click()
        # fill contact form
        self.fill_contact_form(contact)
        # submit contact creation
        wd.find_element(By.XPATH, "//div[@id='content']/form/input[19]").click()
        self.app.navigation.return_to_home_page()
        self.contact_cache = None


    def delete_first_contact(self):
        self.delete_contact_by_index(0)

    def delete_contact_by_index(self, index):
        wd = self.app.wd
        # select first contact
        wd.find_elements(By.NAME, "selected[]")[index].click()
        # submit deletion
        wd.find_element(By.NAME, "delete").click()
        self.app.navigation.return_to_home_page()
        self.contact_cache = None

    def modify_first_contact(self, new_contact_data):
        self.modify_contact_by_index(0, new_contact_data)

    def modify_contact_by_index(self, index, new_contact_data):
        wd = self.app.wd
        self.select_contact_by_index(index)
        self.fill_contact_form(new_contact_data)
        wd.find_element(By.NAME, "update").click()
        self.app.navigation.return_to_home_page()
        self.contact_cache = None

    def select_first_contact(self):
        self.select_contact_by_index(0)

    def select_contact_by_index(self, index):
        wd = self.app.wd
        self.app.navigation.open_home_page()
        wait = WebDriverWait(wd, 10)

        edit = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, f"(//*[@name='entry'])[{index + 1}]//img[@alt='Edit']")
            )
        )
        edit.click()

        wait.until(
            EC.visibility_of_element_located((By.NAME, "firstname"))
        )

    def count(self):
        wd = self.app.wd
        self.app.navigation.open_home_page()
        return len(wd.find_elements(By.NAME, "selected[]"))

    def get_field_value(self, field_name):
        wd = self.app.wd
        self.select_first_contact()
        value = wd.find_element(By.NAME, field_name).get_attribute("value")
        wd.find_element(By.NAME, "update").click()
        self.app.navigation.return_to_home_page()
        return value


    contact_cache = None

    def get_contact_list(self):
        if self.contact_cache is None:
            wd = self.app.wd
            self.app.navigation.open_home_page()
            self.contact_cache = []
            for element in wd.find_elements(By.NAME, "entry"):
                cells = element.find_elements(By.TAG_NAME, "td")
                lastname = cells[1].text
                firstname = cells[2].text
                address = cells[3].text
                all_emails = cells[4].text
                all_phones = cells[5].text
                id = cells[0].find_element(By.TAG_NAME, "input").get_attribute("value")
                self.contact_cache.append(Contact(
                    firstname=firstname,
                    lastname=lastname,
                    id=id,
                    address=address,
                    all_emails_from_home_page=all_emails,
                    all_phones_from_home_page=all_phones))
        return list(self.contact_cache)


    def open_contact_to_edit_by_index(self, index):
        wd = self.app.wd
        self.app.navigation.open_home_page()
        row = wd.find_elements(By.NAME, "entry")[index]
        cell = row.find_elements(By.TAG_NAME, "td")[7]
        cell.find_element(By.TAG_NAME, "a").click()


    def open_contact_view_by_index(self, index):
        wd = self.app.wd
        self.app.navigation.open_home_page()
        row = wd.find_elements(By.NAME, "entry")[index]
        cell = row.find_elements(By.TAG_NAME, "td")[6]
        cell.find_element(By.TAG_NAME, "a").click()


    def get_contact_info_from_edit_page(self, index):
        wd = self.app.wd
        self.open_contact_to_edit_by_index(index)
        firstname = wd.find_element(By.NAME, "firstname").get_attribute("value")
        lastname = wd.find_element(By.NAME, "lastname").get_attribute("value")
        id = wd.find_element(By.NAME, "id").get_attribute("value")
        address = wd.find_element(By.NAME, "address").get_attribute("value")
        homephone = wd.find_element(By.NAME, "home").get_attribute("value")
        workphone = wd.find_element(By.NAME, "work").get_attribute("value")
        mobilephone= wd.find_element(By.NAME, "mobile").get_attribute("value")
        email = wd.find_element(By.NAME, "email").get_attribute("value")
        email2 = wd.find_element(By.NAME, "email2").get_attribute("value")
        email3 = wd.find_element(By.NAME, "email3").get_attribute("value")
        return Contact(firstname=firstname, lastname=lastname, id=id, address=address,
                       homephone=homephone, workphone=workphone, mobilephone=mobilephone,
                       email=email, email2=email2, email3=email3)


    def get_contact_from_view_page(self, index):
        wd = self.app.wd
        self.open_contact_view_by_index(index)
        text = wd.find_element(By.ID, "content").text
        homephone = self.get_phone(text, "H")
        workphone = self.get_phone(text, "W")
        mobilephone = self.get_phone(text, "M")
        return Contact(homephone=homephone, workphone=workphone, mobilephone=mobilephone)

    def get_phone(self, text, prefix):
        phone = re.search(r"^[ \t]*" + prefix + r":[ \t]*(.*)$",
                          text, re.MULTILINE)
        if phone is None:
            return ""
        else:
            return phone.group(1).strip()


