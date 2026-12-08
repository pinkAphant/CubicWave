"""Heavy offset barrel BBQ smoker with hinged lid, firebox door, and smokestack."""
import sand3d as s3d

STEEL = ("steel", "#22252A")
WHEEL = ("steel", "#383E45")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Tubular cart frame seated at z=0
    for sx in (-620, 620):
        for sy in (-240, 240):
            parts.append(s3d.at(s3d.material(s3d.box(f"cart_leg_{sx}_{sy}", 44, 44, 420), *STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cart_shelf", 1280, 520, 36), *STEEL), z=180))
    parts.append(s3d.at(s3d.material(s3d.box("cart_top_rail", 1320, 560, 44), *STEEL), z=400))

    # Two spoked wheels on -X end
    with s3d.facets(10):
        for wy in (-310, 310):
            wheel = s3d.at(s3d.material(s3d.torus(f"wheel_{wy}", 340, 36), *WHEEL), x=-620, y=wy, z=170, rx=90)
            hub = s3d.at(s3d.material(s3d.cylinder(f"wheel_hub_{wy}", 80, 48), *BRASS), x=-620, y=wy, z=170, rx=90)
            parts.extend([wheel, hub])

    # Main horizontal drum on cart (axis along X)
    with s3d.facets(12):
        drum = s3d.at(s3d.material(s3d.cylinder("main_drum", 420, 920), *STEEL), x=-420, z=820, ry=90)
        parts.append(drum)

    # Hinged top lid on main drum
    lid = s3d.at(s3d.material(s3d.cylinder("smoker_lid", 440, 900), *STEEL), x=-410, z=1020, ry=90)
    lid_handle = s3d.at(s3d.material(s3d.box("lid_handle", 240, 36, 36), *BRASS), x=-100, y=-230, z=1080)
    lid_grp = s3d.group("smoker_lid_group", lid, lid_handle)
    parts.append(s3d.joint("smoker_lid_hinge", lid_grp, on=s3d.bbox(drum, "+Y+Z"), kind="revolute", axis="X", range=(0, 95)))

    # Side firebox on +X end
    firebox = s3d.at(s3d.material(s3d.box("firebox", 360, 420, 380), *STEEL), x=545, z=444)
    parts.append(firebox)
    fdoor = s3d.at(s3d.material(s3d.box("firebox_door", 24, 320, 260), *WHEEL), x=730, z=504)
    fknob = s3d.at(s3d.material(s3d.box("firebox_knob", 30, 40, 40), *BRASS), x=745, z=620)
    fdoor_grp = s3d.group("firebox_door_group", fdoor, fknob)
    parts.append(s3d.joint("firebox_door_hinge", fdoor_grp, on=s3d.bbox(firebox, "+X-Z"), kind="revolute", axis="Z", range=(0, 100)))

    # Tall smokestack on firebox
    with s3d.facets(8):
        stack = s3d.at(s3d.material(s3d.cylinder("smokestack", 120, 460), *STEEL), x=545, y=120, z=824)
        cap = s3d.at(s3d.material(s3d.cone("smokestack_cap", 160, 60, d2=40), *WHEEL), x=545, y=120, z=1220)
        parts.extend([stack, cap])

    return s3d.assembly("sd_bbq_smoker_offset_barrel_horizontal", *parts)
