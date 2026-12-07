"""Weathered US desert highway route-shield sign bolted to a galvanized U-channel post (640x160x2320 mm)."""
import sand3d as s3d

POST = ("brushed_steel", "#8C9298")
SIGN_WHT = ("painted_metal", "#D2CCC0")
BORDER_BLK = ("painted_metal", "#26282C")
RUST = ("steel", "#6E4228")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("base_collar", 160, 160, 45), *RUST))
    parts.append(s3d.at(s3d.material(s3d.box("u_post", 68, 42, 2240), *POST), z=0))
    # Shield-shaped highway sign plate
    parts.append(s3d.at(s3d.material(s3d.box("plate_back", 620, 16, 620), *BORDER_BLK), y=-30, z=1660))
    parts.append(s3d.at(s3d.material(s3d.box("plate_face", 560, 10, 560), *SIGN_WHT), y=-36, z=1690))
    parts.append(s3d.at(s3d.material(s3d.box("rust_spot", 160, 12, 130), *RUST), x=140, y=-38, z=1740))
    asm = s3d.assembly("highway_sign_route_shield", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
