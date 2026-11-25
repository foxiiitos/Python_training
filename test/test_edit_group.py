

from model.group import Group

def test_edit_group(app):
    app.session.login(username="admin", password="secret")
    app.group.edit(Group(name="Friends", header="my friends", footer="123 test"))
    app.session.logout()
