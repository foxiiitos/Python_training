
from model.group import Group

def test_add_group(app):
    app.group.create(Group(name="group555", header="grgrgrg", footer="byebyee"))

def test_add_empty_group(app):
    app.group.create(Group(name="", header="", footer=""))
