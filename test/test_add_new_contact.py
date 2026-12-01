
from model.contact import Contact

def test_add_new_empty_contact(app):
    app.contact.create(Contact(firstname="", middlename="", lastname="", address="", mobile=""))

def test_add_new_contact(app):
    app.contact.create(Contact(firstname="ivan", middlename="romanovich", lastname="petrov", address="Sadovaya13", mobile="89876543210"))


