"""Bent yellow chevron curve-alignment highway sign anchored in a desert rock pile (680x580x1980 mm)."""
import sand3d as s3d

YEL = ("painted_metal", "#D4A422")
BLK = ("painted_metal", "#24262A")
POST = ("steel", "#684430")
ROCK = ("rock", "#8A7B68")


def build():
    parts = []
    # Rock pile weighting the post base
    with s3d.facets(10):
        for rx, ry, d in ((-140, -90, 210), (130, -80, 195), (20, 130, 230), (-90, 110, 180)):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"rock_{rx}_{ry}", d), *ROCK), x=rx, y=ry, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("bent_post", 56, 40, 1880), *POST), z=0, ry=6))
    parts.append(s3d.at(s3d.material(s3d.box("chevron_plate", 520, 16, 660), *YEL), x=145, y=-32, z=1320, ry=6))
    parts.append(s3d.at(s3d.material(s3d.box("chev_u", 280, 10, 72), *BLK), x=145, y=-42, z=1720, ry=42))
    parts.append(s3d.at(s3d.material(s3d.box("chev_d", 280, 10, 72), *BLK), x=145, y=-42, z=1530, ry=-36))
    asm = s3d.assembly("highway_sign_chevron_curve", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
