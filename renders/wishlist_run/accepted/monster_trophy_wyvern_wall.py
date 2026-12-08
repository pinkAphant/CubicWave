"""Mounted Wyvern Jaw Plaque 640x560x740 mm seated at z=0."""
import sand3d as s3d

WALNUT = ("walnut", "#523420")
BONE = ("plastic", "#D8D0BC")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Shield-shaped walnut trophy plaque seated at z=0
    with s3d.facets(8):
        plaque = s3d.extrude("walnut_plaque", s3d.polygon(8, 560), 60)
        parts.append(s3d.at(s3d.material(plaque, *WALNUT), y=220, z=370, rx=90))

    # Snarling wyvern skull mounted on plaque
    with s3d.facets(8):
        cranium = s3d.at(s3d.material(s3d.sphere("wyvern_cranium", 220), *BONE), y=-40, z=420)
        snout = s3d.at(s3d.material(s3d.wedge("wyvern_snout", 140, 260, 120), *BONE), y=-220, z=440)
        jaw = s3d.at(s3d.material(s3d.box("wyvern_jaw", 120, 240, 40), *BONE), y=-200, z=360)
        parts.extend([cranium, snout, jaw])
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"horn_{sx}", 36, 180, 36), *BONE), x=sx * 80, y=40, z=520, rx=-25))
            parts.append(s3d.at(s3d.material(s3d.box(f"tooth_{sx}", 24, 40, 60), *BONE), x=sx * 40, y=-320, z=400))

    # Brass nameplate
    parts.append(s3d.at(s3d.material(s3d.box("brass_nameplate", 260, 20, 70), *BRASS), y=-20, z=180))

    return s3d.assembly("monster_trophy_wyvern_wall", *parts)
