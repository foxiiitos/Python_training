

from model.contact import Contact


def test_modify_contact_address(app):
    if app.contact.count() == 0:
        app.contact.create(Contact(firstname="Vova", lastname="Koshkin", mobile="333555444"))

    address = app.contact.get_field_value("address")

    if address == "":
        app.contact.modify_first_contact(Contact(address="New address"))
    else:
        app.contact.modify_first_contact(Contact(address=""))

def test_modify_contact_mobile(app):
    if app.contact.count() == 0:
        app.contact.create(Contact(firstname="test", lastname="test"))

    mobile = app.contact.get_field_value("mobile")

    if mobile == "":
        app.contact.modify_first_contact(Contact(mobile="New mobile"))
    else:
        app.contact.modify_first_contact(Contact(mobile=""))

