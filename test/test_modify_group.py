
from model.group import Group

def test_modify_group_name(app):
    old_groups = app.group.get_group_list()
    group = Group(name="new group")
    group.id = old_groups[0].id
    app.group.modify_first_group(group)
    new_groups = app.group.get_group_list()
    assert len(old_groups) == len(new_groups)
    old_groups[0] = group
    assert sorted (old_groups, key=Group.id_or_max) == sorted(new_groups, key=Group.id_or_max)


    # if app.group.count() == 0:
    #     app.group.create(Group(name="new group"))
    # name = app.group.get_field_value("group_name")
    # if name == "":
    #     app.group.modify_first_group(Group(name="New name111"))
    # else:
    #     app.group.modify_first_group(Group(name="star"))
    #
    # new_groups = app.group.get_group_list()
    # assert len(old_groups) == len(new_groups)

# def test_modify_group_header(app):
#     old_groups = app.group.get_group_list()
#     if app.group.count() == 0:
#         app.group.create(Group(name="test33", header="header9988"))
#
#     header = app.group.get_field_value("group_header")
#
#     if header == "":
#         app.group.modify_first_group(Group(header="New header58686"))
#     else:
#         app.group.modify_first_group(Group(header="crab"))
#
#     new_groups = app.group.get_group_list()
#     assert len(old_groups) == len(new_groups)