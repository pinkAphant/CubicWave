"""Twin-lightgun arcade shooter cabinet with recessed CRT and tethered guns."""
import sand3d as s3d

CAB = ("painted_metal", "#24262A")
TRIM = ("painted_metal", "#3A3F48")
SCREEN = ("light", "#44AAFF")
MARQUEE = ("light", "#FF4422")
GUN_RED = ("plastic", "#C43228")
GUN_BLUE = ("plastic", "#2E5888")
STEEL = ("steel", "#2A2E34")

W, D, H = 840, 1180, 1920


def build():
    parts = []
    # Wide lower cabinet (z=0..920)
    parts.append(s3d.at(s3d.material(s3d.box("lower_cabinet", 840, 720, 920), *CAB), y=120, z=0))
    # Side cheek panels (z=920..1920)
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"cheek_{sx}", 40, 720, 1000), *CAB), x=sx * 400, y=120, z=920))
    # Overhead marquee header (z=1720..1920)
    parts.append(s3d.at(s3d.material(s3d.box("marquee_header", 840, 720, 200), *CAB), y=120, z=1720))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_glow", 740, 24, 140), *MARQUEE), y=-244, z=1750))

    # Deep recessed 33-inch CRT monitor (front at y=-240)
    parts.append(s3d.at(s3d.material(s3d.box("crt_bezel", 760, 40, 760), *STEEL), y=-260, z=940))
    parts.append(s3d.at(s3d.material(s3d.box("crt_screen", 640, 20, 620), *SCREEN), y=-270, z=1010))

    # Front holster pedestal holding two tethered lightguns
    parts.append(s3d.at(s3d.material(s3d.box("holster_pedestal", 420, 180, 120), *TRIM), y=-320, z=800))
    with s3d.facets(8):
        for gx, gmat, gname in ((-110, GUN_RED, "lightgun_red"), (110, GUN_BLUE, "lightgun_blue")):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"{gname}_grip", 44, 140), *gmat), x=gx, y=-340, z=920))
            parts.append(s3d.at(s3d.material(s3d.box(f"{gname}_barrel", 48, 220, 48), *gmat), x=gx, y=-380, z=1040))

    return s3d.assembly("arcade_lightgun_shooter_cab", *parts)
