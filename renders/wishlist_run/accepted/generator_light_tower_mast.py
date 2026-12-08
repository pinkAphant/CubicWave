"""Towable diesel floodlight-tower trailer with telescoping mast and four halogen pods."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
MAST = ("brushed_steel", "#969CA2")
LIGHT = ("light", "#FFF4CC")
DIESEL = ("painted_metal", "#3A4A40")
TIRE = ("rubber", "#1E2024")


def build():
    parts = []
    # Wheeled trailer chassis (1550 x 2450 x 3400)
    for sx in (-680, 680):
        for sy in (-980, 980):
            parts.append(s3d.at(s3d.material(s3d.box(f"outrigger_{sx}_{sy}", 120, 120, 220), *STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("trailer_chassis", 1420, 2320, 180), *STEEL), z=200))
    with s3d.facets(14):
        for sx in (-720, 720):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"trailer_wheel_{sx}", 420, 110), *TIRE), x=sx, y=-200, z=210, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("diesel_engine_box", 1100, 1400, 960), *DIESEL), z=380))
    parts.append(s3d.at(s3d.material(s3d.box("tow_drawbar", 120, 420, 120), *STEEL), y=-1320, z=240))

    # Tall telescoping mast (z = 1340 .. 3120)
    parts.append(s3d.at(s3d.material(s3d.box("mast_base", 420, 420, 240), *STEEL), z=1340))
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_lower", 180, 1100), *MAST), z=1580))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_upper", 120, 1100), *MAST), z=2680))

    # Four rectangular halogen floodlight pods at top (z = 3120 .. 3400)
    parts.append(s3d.at(s3d.material(s3d.box("light_head_frame", 1360, 220, 280), *STEEL), z=3120))
    for lx in (-480, -160, 160, 480):
        parts.append(s3d.at(s3d.material(s3d.box(f"halogen_pod_{lx}", 280, 180, 240), *LIGHT), x=lx, y=-20, z=3140))

    return s3d.assembly("generator_light_tower_mast", *parts)
