"""Small desert lean-to corrugated iron tool shed with sloped roof and plank door (2100x1850x2350 mm)."""
import sand3d as s3d

GALV = ("brushed_steel", "#8F959C")
RUST = ("steel", "#704228")
PINE = ("pine", "#8A6C4A")


def build():
    parts = []
    # Corner timber posts
    for sx in (-950, 950):
        parts.append(s3d.at(s3d.material(s3d.box(f"post_f_{sx}", 95, 95, 2220), *PINE), x=sx, y=-820, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"post_b_{sx}", 95, 95, 1980), *PINE), x=sx, y=820, z=0))
    # Corrugated side, back, and front walls with door cutout
    parts.append(s3d.at(s3d.material(s3d.box("wall_l", 32, 1680, 2060), *GALV), x=-960, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("wall_r", 32, 1680, 2060), *RUST), x=960, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("wall_b", 1960, 32, 1980), *GALV), y=830, z=0))
    front = s3d.at(s3d.material(s3d.box("wall_f", 1960, 32, 2200), *GALV), y=-830, z=0)
    door_cut = s3d.at(s3d.box("door_cut", 820, 80, 1860), x=-160, y=-830, z=0)
    parts.append(s3d.cut(front, door_cut))
    # Hinged wooden plank door
    parts.append(s3d.at(s3d.material(s3d.box("plank_door", 800, 42, 1840), *PINE), x=-160, y=-848, z=10))
    # Sloped overhanging corrugated roof + ridge ribs
    parts.append(s3d.at(s3d.material(s3d.box("roof_sheet", 2140, 1950, 28), *RUST), z=2130, rx=-8))
    for rx in range(-950, 951, 190):
        parts.append(s3d.at(s3d.material(s3d.box(f"rib_{rx}", 38, 1940, 24), *GALV), x=rx, z=2155, rx=-8))
    asm = s3d.assembly("corrugated_shack_leanto_shed", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
