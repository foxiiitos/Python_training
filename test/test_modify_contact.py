

from model.contact import Contact


def test_modify_contact_address(app):
    app.contact.modify_first_contact(Contact(address="New address"))

def test_modify_contact_mobile(app):
    app.contact.modify_first_contact(Contact(mobile="New mobile"))

