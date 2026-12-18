import getopt
import os.path
import random
import string
import sys
import jsonpickle
from model.contact import Contact


try:
    opts, args = getopt.getopt(sys.argv[1:], "n:f:", ["number=", "file="])
except getopt.GetoptError as err:
    print(err)
    sys.exit(2)


n = 5
f = "data/contacts.json"


for o, a in opts:
    if o in ("-n", "--number"):
        if not a.isdecimal():
            sys.exit("Укажи целое число контактов от 0 и больше")
        n = int(a)
    elif o in ("-f", "--file"):
        f = a


def random_string(prefix, maxlen):
    symbols = string.ascii_letters + string.digits
    length = random.randint(1, maxlen)
    return prefix + "".join(random.choice(symbols) for i in range(length))


def random_phone():
    return "".join(random.choice(string.digits) for i in range(10))


testdata = [
    Contact(firstname="", middlename="", lastname="", address="",
            homephone="", mobilephone="", workphone="",
            email="", email2="", email3="")
] + [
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
    for i in range(n)
]

file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", f)

with open(file, "w", encoding="utf-8") as out:
    jsonpickle.set_encoder_options("json", indent=2)
    out.write(jsonpickle.encode(testdata, keys=True))