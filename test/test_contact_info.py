from random import randrange
from model.contact import Contact
from test.test_phones import merge_phones_like_on_home_page


def merge_emails_like_on_home_page(contact):
    emails = [contact.email, contact.email2, contact.email3]
    return "\n".join(filter(None, emails))


def test_contact_on_home_page(app):
    if app.contact.count() == 0:
        app.contact.create(Contact(
            firstname="Ivan",
            lastname="Petrov",
            address="Sadovaya 13",
            homephone="123345",
            mobilephone="89876543210",
            workphone="654321",
            email="ivan@example.com",
            email2="petrov@example.com",
            email3="work@example.com"
        ))

    contacts = app.contact.get_contact_list()
    index = randrange(len(contacts))
    home = contacts[index]
    edit = app.contact.get_contact_info_from_edit_page(index)

    assert home.id == edit.id
    assert home.firstname == edit.firstname
    assert home.lastname == edit.lastname
    assert home.address == edit.address
    assert home.all_phones_from_home_page == merge_phones_like_on_home_page(edit)
    assert home.all_emails_from_home_page == merge_emails_like_on_home_page(edit)