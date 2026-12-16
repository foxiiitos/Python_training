from model.contact import Contact
import random
import string
import pytest

def random_string(prefix, maxlen):
    symbols = string.ascii_letters + string.digits
    length = random.randint(1, maxlen)
    return prefix + "".join(random.choice(symbols) for i in range(length))

def random_phone():
    return "".join(random.choice(string.digits) for i in range(10))

testdata = [
    Contact(firstname="", middlename="", lastname="", address="",
            homephone="", mobilephone="", workphone="",
            email="", email2="", email3="")] +[
    Contact(
        firstname=random_string("First", 10),
        middlename=random_string("Middle", 10),
        lastname=random_string("Last", 10),
        address=random_string("Street ", 20),
        homephone=random_phone(),
        mobilephone=random_phone(),
        workphone=random_phone(),
        email=random_string("user", 10) + "@example.com",
        email2=random_string("home", 10) + "@example.com",
        email3=random_string("work", 10) + "@example.com"
    )
    for i in range(5)]

@pytest.mark.parametrize("contact", testdata, ids=[repr(x) for x in testdata])
def test_add_new_contact(app, contact):
    old_contacts = app.contact.get_contact_list()
    app.contact.create(contact)
    assert len(old_contacts) + 1 == app.contact.count()
    new_contacts = app.contact.get_contact_list()
    old_contacts.append(contact)
    assert sorted(old_contacts, key=Contact.id_or_max) == sorted(new_contacts, key=Contact.id_or_max)
