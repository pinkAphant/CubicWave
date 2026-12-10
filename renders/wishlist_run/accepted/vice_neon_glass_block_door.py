"""Vice City C12 sunset_neon glass block door with curved glass-block sidelights."""
import sand3d as s3d

PURPLE = ("painted_metal", "#3C1E5C")
MAGENTA = ("light", "#FF2E93")
CYAN = ("light", "#00F0FF")
GLASS = ("glass", "#88E8FF")
STEEL = ("brushed_steel", "#B8C2CC")


def build():
    parts = []
    # Deep purple threshold and outer frame (1500 x 350 x 2150)
    parts.append(s3d.at(s3d.material(s3d.box("threshold", 1500, 350, 40), *PURPLE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_left", 120, 180, 2110), *PURPLE), x=-690, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_right", 120, 180, 2110), *PURPLE), x=690, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("lintel", 1500, 180, 140), *PURPLE), z=2010))
    parts.append(s3d.at(s3d.material(s3d.box("neon_lintel_magenta", 1380, 24, 36), *MAGENTA), y=-96, z=2062))

    # Glowing magenta and cyan neon double glass lobby door
    for side, sx in [("left", -315), ("right", 315)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"door_glass_{side}", 600, 24, 1940), *GLASS), x=sx, z=40))
        parts.append(s3d.at(s3d.material(s3d.box(f"door_stile_l_{side}", 44, 44, 1960), *PURPLE), x=sx - 278, y=-20, z=40))
        parts.append(s3d.at(s3d.material(s3d.box(f"door_stile_r_{side}", 44, 44, 1960), *PURPLE), x=sx + 278, y=-20, z=40))
        parts.append(s3d.at(s3d.material(s3d.box(f"door_rail_top_{side}", 600, 44, 56), *PURPLE), x=sx, y=-20, z=1944))
        parts.append(s3d.at(s3d.material(s3d.box(f"door_rail_mid_{side}", 600, 44, 44), *CYAN), x=sx, y=-20, z=1020))
        parts.append(s3d.at(s3d.material(s3d.box(f"door_handle_{side}", 24, 44, 280), *STEEL), x=sx + (220 if sx < 0 else -220), y=-48, z=960))

    # Curved glass-block sidelights flanking the door
    with s3d.facets(8):
        for side, sx in [("left", -525), ("right", 525)]:
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"sidelight_glass_{side}", 160, 1940), *GLASS), x=sx, y=20, z=40))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"sidelight_neon_{side}", 176, 40), *CYAN), x=sx, y=20, z=1020))

    return s3d.assembly("vice_neon_glass_block_door", *parts)
