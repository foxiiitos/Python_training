

from model.contact import Contact

def test_edit_contact(app):
    app.session.login(username="admin", password="secret")
    app.contact.edit(Contact(firstname="roman", middlename="Kuzmich", lastname="Krujkov", address="Sadovaya13 test", mobile="8987659999"))
    app.session.logout()
