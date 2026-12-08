"""Patriotic folding cookout drink table with scissor legs and draped skirt."""
import sand3d as s3d

STEEL = ("steel", "#B0B8C0")
WHITE = ("plastic", "#F4F0EA")
BLUE = ("fabric", "#2452B8")
RED = ("fabric", "#D82228")


def build():
    parts = []
    # Steel scissor legs seated at z=0
    for sx in (-620, 620):
        parts.append(s3d.at(s3d.material(s3d.box(f"scissor_leg_a_{sx}", 32, 32, 780), *STEEL), x=sx, y=-220, z=0, rx=-16))
        parts.append(s3d.at(s3d.material(s3d.box(f"scissor_leg_b_{sx}", 32, 32, 780), *STEEL), x=sx, y=220, z=0, rx=16))
        parts.append(s3d.at(s3d.material(s3d.box(f"scissor_pivot_{sx}", 44, 44, 44), *STEEL), x=sx, y=0, z=380))
    # Blow-molded white table top
    parts.append(s3d.at(s3d.material(s3d.box("table_top", 1380, 640, 44), *WHITE), z=776))
    # Blue and red pleated fabric skirt draped around table
    parts.append(s3d.at(s3d.material(s3d.box("skirt_blue", 1360, 620, 220), *BLUE), z=556))
    parts.append(s3d.at(s3d.material(s3d.box("skirt_red_hem", 1370, 630, 60), *RED), z=506))
    # Stack of red plastic cups
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cup_stack", 84, 160), *RED), x=-420, y=0, z=820))
    return s3d.assembly("sd_lemonade_stand_folding_tailgate_table", *parts)
