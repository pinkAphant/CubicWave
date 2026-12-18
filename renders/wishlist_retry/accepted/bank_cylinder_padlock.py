import sand3d as s3d

BLUE = ("painted_metal", "#2D5A9E")
BRASS = ("brass", "#D6B04A")
DARK = ("painted_metal", "#20242A")


def build():
    with s3d.facets(22):
        body = s3d.material(s3d.cylinder("cylindrical_savings_tin", 98, 122), *BLUE)
        lid = s3d.at(s3d.material(s3d.cylinder("slotted_lid", 98, 14), *BLUE), z=122)
        hasp = s3d.at(s3d.material(s3d.box("lid_hasp", 28, 12, 12), *DARK), y=-43, z=128)
        lock = s3d.at(s3d.material(s3d.box("mini_padlock_body", 28, 12, 28), *BRASS), y=-43, z=92)
        shackle = s3d.at(s3d.material(s3d.box("padlock_shackle", 20, 8, 16), *BRASS), y=-43, z=112)
    return s3d.assembly("bank_cylinder_padlock", body, lid, hasp, lock, shackle)
