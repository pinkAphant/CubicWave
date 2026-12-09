"""Vintage summer ice-cream pushcart with twin spoked wheels, hinged freezer lid, and striped umbrella."""
import sand3d as s3d

CREAM = ("painted_metal", "#F4F0EA")
RED = ("fabric", "#D82228")
STEEL = ("steel", "#B0B8C0")
RUBBER = ("rubber", "#22252A")
CHROME = ("chrome", "#D8DEE6")


def build():
    parts = []
    with s3d.facets(10):
        for side, wx in [("left", -520), ("right", 520)]:
            wheel = s3d.at(s3d.material(s3d.torus(f"cart_wheel_{side}", 340, 36), *RUBBER), x=wx, y=0, z=170, ry=90)
            hub = s3d.at(s3d.material(s3d.cylinder(f"wheel_hub_{side}", 72, 48), *STEEL), x=wx - 24, y=0, z=170, ry=90)
            parts.extend([wheel, hub])
            for i, ang in enumerate((0, 45, 90, 135)):
                spoke = s3d.at(s3d.material(s3d.box(f"wheel_spoke_{side}_{i}", 16, 150, 16), *STEEL), x=wx, y=0, z=170, rx=ang)
                parts.append(spoke)

    axle = s3d.at(s3d.material(s3d.cylinder("cart_axle", 32, 1060), *STEEL), x=-530, y=0, z=170, ry=90)
    chassis = s3d.at(s3d.material(s3d.box("cart_chassis", 960, 480, 40), *STEEL), x=0, y=0, z=220)
    parts.extend([axle, chassis])

    body = s3d.at(s3d.material(s3d.box("freezer_body", 920, 460, 560), *CREAM), x=0, y=0, z=260)
    trim = s3d.at(s3d.material(s3d.box("freezer_red_band", 932, 472, 120), *RED), x=0, y=0, z=420)
    handle = s3d.at(s3d.material(s3d.box("push_handle", 40, 420, 40), *CHROME), x=490, y=0, z=780)
    parts.extend([body, trim, handle])

    lid = s3d.at(s3d.material(s3d.box("freezer_lid", 930, 470, 44), *CREAM), x=0, y=0, z=820)
    lid_knob = s3d.at(s3d.material(s3d.box("lid_handle", 140, 32, 24), *CHROME), x=0, y=-245, z=840)
    lid_grp = s3d.group("freezer_lid_group", lid, lid_knob)
    parts.append(s3d.joint("freezer_lid_hinge", lid_grp, on=s3d.bbox(body, "+Y+Z"), kind="revolute", axis="X", range=(0, 95)))

    with s3d.facets(8):
        pole = s3d.at(s3d.material(s3d.cylinder("umbrella_pole", 36, 1020), *CHROME), x=-280, y=120, z=820)
        canopy = s3d.at(s3d.material(s3d.cone("umbrella_canopy", 1150, 220, d2=120), *RED), x=-280, y=120, z=1630)
        parts.extend([pole, canopy])

    return s3d.assembly("sd_lemonade_stand_ice_cream_pushcart", *parts)
