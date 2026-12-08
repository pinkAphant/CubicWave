"""shop_plasma_cutter_cart — 480x820x980 mm inverter plasma cutter on shop cart."""
import sand3d as s3d

ORANGE = ("painted_metal", "#D85824")
DARK = ("painted_metal", "#23262A")
STEEL = ("brushed_steel", "#AEB6BE")
CYAN = ("light", "#48E8FF")
RUBBER = ("rubber", "#1B1D20")


def build():
    parts = []
    # four caster wheels (d=80)
    with s3d.facets(8):
        for i, (wx, wy) in enumerate(((-190, -340), (190, -340), (-190, 340), (190, 340))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{i}", 80, 40), *RUBBER), x=wx, y=wy, z=40, ry=90))
    # cart frame: two side rails + lower shelf + top deck
    for i, sx in enumerate((-210, 210)):
        parts.append(s3d.at(s3d.material(s3d.box(f"side_rail_{i}", 30, 820, 30), *DARK), x=sx, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 420, 760, 24), *DARK), z=110))
    parts.append(s3d.at(s3d.material(s3d.box("top_deck", 480, 820, 30), *DARK), z=560))
    # push handle
    parts.append(s3d.at(s3d.material(s3d.box("handle_post", 30, 30, 390), *DARK), x=-190, y=380, z=590))
    parts.append(s3d.at(s3d.material(s3d.box("handle_grip", 420, 30, 30), *DARK), y=380, z=950))
    # plasma cutter body
    parts.append(s3d.at(s3d.material(s3d.box("cutter_body", 420, 620, 330), *ORANGE), z=590))
    parts.append(s3d.at(s3d.material(s3d.box("readout_bezel", 200, 20, 90), *DARK), y=-312, z=760))
    parts.append(s3d.at(s3d.material(s3d.box("amperage_readout", 170, 12, 60), *CYAN), y=-316, z=775))
    # torch holder + coiled torch whip + ground clamp
    parts.append(s3d.at(s3d.material(s3d.box("torch_holder", 60, 60, 120), *DARK), x=240, y=-100, z=640))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.torus("torch_whip_coil", 150, 26), *RUBBER), x=250, y=60, z=700, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("ground_clamp", 60, 90, 50), *STEEL), x=250, y=-260, z=620))
    return s3d.assembly("shop_plasma_cutter_cart", *parts)
