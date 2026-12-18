from data.add_group import constant
from model.contact import Contact
import random
import string

constant = [
    Contact(firstname="name1", middlename="mdlname1", lastname="lstname1", address="address1",
            homephone="12345", mobilephone="67890", workphone="09876",
            email="email@email.com", email2="email2@email.com", email3="email3@email.com")
]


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