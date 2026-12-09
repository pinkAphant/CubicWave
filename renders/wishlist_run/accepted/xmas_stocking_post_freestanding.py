"""Freestanding wrought-iron 4-stocking coat-tree stand with brass finial."""
import sand3d as s3d

STEEL = ("steel", "#1E2226")
BRASS = ("brass", "#D4A843")
VELVET = ("velvet", "#C92A2A")
SNOW = ("snow", "#F4F6F8")

WIDTH = 480
DEPTH = 420
HEIGHT = 1380


def build():
    parts = []
    with s3d.facets(8):
        # 4-leg wrought-iron tripod base seated at z=0
        for i, (lx, ly) in enumerate([(-180, -180), (180, -180), (-180, 180), (180, 180)]):
            foot = s3d.at(s3d.material(s3d.cylinder(f"base_foot_{i}", 48, 24), *STEEL), x=lx, y=ly, z=0)
            leg = s3d.at(s3d.material(s3d.cylinder(f"base_leg_{i}", 24, 180), *STEEL), x=lx, y=ly, z=24)
            parts.extend([foot, leg])

        hub = s3d.at(s3d.material(s3d.cylinder("base_hub", 120, 48), *STEEL), z=180)
        pole = s3d.at(s3d.material(s3d.cylinder("upright_pole", 44, 1080), *STEEL), z=228)
        finial = s3d.at(s3d.material(s3d.sphere("brass_finial", 72), *BRASS), z=1308)
        parts.extend([hub, pole, finial])

        # 4 curved hooks holding stuffed velvet stockings
        stocking_specs = [
            (-1, -1, 0),
            (1, -1, 1),
            (-1, 1, 2),
            (1, 1, 3),
        ]
        for sx, sy, idx in stocking_specs:
            hx = sx * 110
            hy = sy * 110
            hz = 1180 - idx * 24
            arm = s3d.at(s3d.material(s3d.cylinder(f"hook_arm_{idx}", 18, 140), *STEEL), x=sx * 20, y=hy, z=hz, ry=sx * 90)
            hook = s3d.at(s3d.material(s3d.cylinder(f"hook_tip_{idx}", 24, 48), *BRASS), x=hx, y=hy, z=hz - 40)
            stocking = s3d.at(s3d.material(s3d.box(f"velvet_stocking_{idx}", 96, 64, 220), *VELVET), x=hx, y=hy, z=hz - 250)
            cuff = s3d.at(s3d.material(s3d.box(f"stocking_cuff_{idx}", 104, 72, 36), *SNOW), x=hx, y=hy, z=hz - 66)
            parts.extend([arm, hook, stocking, cuff])

    return s3d.assembly("xmas_stocking_post_freestanding", *parts)
