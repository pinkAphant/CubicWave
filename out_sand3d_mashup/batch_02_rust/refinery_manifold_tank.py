"""Three-tank manifold refinery with catwalk grate and tall exhaust 2320x1240x2460 mm."""
import sand3d as s3d

TANK = ("painted_metal", "#586058")
STEEL = ("steel", "#3D4248")
RUST = ("painted_metal", "#7F442C")
FIRE = ("light", "#FF5E18")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("steel_deck", 2320, 1240, 120), *STEEL), z=0))
    with s3d.facets(12):
        for sx in (-740, 0, 740):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tank_{sx}", 620, 1280), *TANK), x=sx, z=280))
            parts.append(s3d.at(s3d.material(s3d.box(f"stand_{sx}", 640, 640, 160), *STEEL), x=sx, z=120))
        parts.append(s3d.at(s3d.material(s3d.tube("main_stack", 260, 200, 900), *RUST), x=-740, z=1560))
    parts.append(s3d.at(s3d.material(s3d.box("manifold_bar", 1680, 120, 120), *RUST), z=1620))
    parts.append(s3d.at(s3d.material(s3d.box("firebox_glow", 380, 90, 160), *FIRE), x=-740, y=-320, z=160))
    return s3d.assembly("refinery_manifold_tank", *parts)
