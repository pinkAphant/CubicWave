"""Retro pastel ice-cream truck with hinged service window and waffle-cone topper."""
import sand3d as s3d

PINK = ("painted_metal", "#F2D4DC")
CYAN = ("painted_metal", "#82D4E8")
CREAM = ("painted_metal", "#F5EFE0")
TIRE = ("rubber", "#22252A")
HUB = ("chrome", "#D8DEE6")
GLASS = ("glass", "#B8E4F0")
CONE = ("plastic", "#F4D8A0")
MARQUEE = ("light", "#FFE468")
STEEL = ("steel", "#343A42")


def build():
    parts = []
    with s3d.facets(14):
        for i, (wx, wy) in enumerate(((-1020, -1480), (1020, -1480), (-1020, 1480), (1020, 1480))):
            wheel = s3d.at(s3d.material(s3d.cylinder(f"tire_{i}", 620, 180), *TIRE), x=wx, y=wy, z=310, ry=90)
            hub = s3d.at(s3d.material(s3d.cylinder(f"hub_{i}", 320, 200), *HUB), x=wx, y=wy, z=310, ry=90)
            parts.extend([wheel, hub])

    chassis = s3d.at(s3d.material(s3d.box("chassis_frame", 1860, 5080, 140), *STEEL), z=240)
    cab_lower = s3d.at(s3d.material(s3d.box("cab_lower_body", 1920, 1720, 760), *CYAN), y=-1620, z=380)
    cab_upper = s3d.at(s3d.material(s3d.box("cab_upper_body", 1840, 1560, 680), *PINK), y=-1580, z=1140)
    windshield = s3d.at(s3d.material(s3d.box("windshield_glass", 1680, 40, 520), *GLASS), y=-2360, z=1220)
    parts.extend([chassis, cab_lower, cab_upper, windshield])

    cargo_body = s3d.at(s3d.material(s3d.box("cargo_body", 1920, 2960, 1420), *PINK), y=960, z=380)
    roof = s3d.at(s3d.material(s3d.box("cyan_roof", 1960, 3020, 120), *CYAN), y=960, z=1800)
    parts.extend([cargo_body, roof])

    # Side serving window awning on -X side (hinged at top edge z=1680)
    awning = s3d.at(s3d.material(s3d.box("service_awning_panel", 40, 1280, 560), *CYAN), x=-980, y=680, z=1120)
    awning_grp = s3d.group("service_window_hinge_grp", awning)
    s3d.joint("service_window_hinge", awning_grp, on=s3d.bbox(cargo_body, "-X+Z"), kind="revolute", axis="X", range=(0, 75))
    parts.append(awning_grp)

    # Giant roof-mounted waffle-cone topper (<= 2480 mm total Z)
    with s3d.facets(14):
        cone = s3d.at(s3d.material(s3d.cone("waffle_cone_topper", 120, 340, d2=320), *CONE), x=0, y=960, z=1920)
        scoop = s3d.at(s3d.material(s3d.sphere("ice_cream_scoop", 360), *PINK), x=0, y=960, z=2120)
        parts.extend([cone, scoop])

    # Glowing marquee sign on roof front
    marquee = s3d.at(s3d.material(s3d.box("roof_marquee_sign", 1120, 180, 260), *MARQUEE), x=0, y=-120, z=1920)
    parts.append(marquee)

    return s3d.assembly("roadtrip_ice_cream_truck", *parts)
