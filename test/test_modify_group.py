
from model.group import Group

def test_modify_group_name(app):
    if app.group.count() == 0:
        app.group.create(Group(name="group6767"))

    name = app.group.get_field_value("group_name")

    if name == "":
        app.group.modify_first_group(Group(name="New name111"))
    else:
        app.group.modify_first_group(Group(name="star"))


def test_modify_group_header(app):
    if app.group.count() == 0:
        app.group.create(Group(name="test33", header="header9988"))

    header = app.group.get_field_value("group_header")

    if header == "":
        app.group.modify_first_group(Group(header="New header58686"))
    else:
        app.group.modify_first_group(Group(header="crab"))
