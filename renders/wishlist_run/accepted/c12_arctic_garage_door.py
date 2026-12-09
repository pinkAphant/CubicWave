"""Rust C12 arctic skin garage door seated at z=0: frost white and ice blue sectional roll-up door with horizontal ribs and side tracks."""
import sand3d as s3d

WHITE = ("painted_metal", "#DCE4EC")
BLUE = ("painted_metal", "#5FA8D3")
STEEL = ("steel", "#343A40")


def build():
    parts = []
    # side tracks (full height)
    for sx in (-1020, 1020):
        parts.append(s3d.material(s3d.at(s3d.box("track", 160, 180, 2400), x=sx, z=0), *STEEL))
    # frost white sectional door with ice blue ribs
    door = s3d.at(s3d.box("door_panel", 1880, 60, 2280), z=0)
    parts.append(s3d.material(door, *WHITE))
    for i in range(6):
        parts.append(s3d.material(
            s3d.at(s3d.box("rib", 1880, 20, 120), y=-40, z=120 + i * 360), *BLUE))
    # ice blue bottom seal
    parts.append(s3d.material(s3d.at(s3d.box("seal", 1880, 80, 120), y=-10, z=0), *BLUE))
    return s3d.assembly("c12_arctic_garage_door", *parts)
