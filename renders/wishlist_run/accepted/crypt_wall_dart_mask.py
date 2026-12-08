"""Wall Demon Dart-Trap Mask 460x240x540 mm seated at z=0: carved rock scowling gargoyle relief plaque with open mouth aperture hiding three protruding steel dart tips."""
import sand3d as s3d

ROCK = ("rock", "#64686C")
STEEL = ("steel", "#9AA4AE")


def build():
    plaque = s3d.chamfer(s3d.box("gargoyle_plaque", 460, 120, 540), 18)
    plaque = s3d.at(plaque, y=60, z=0)
    plaque = s3d.material(plaque, *ROCK)

    parts = [plaque]
    # protruding brow ridge and cheekbone relief
    brow = s3d.at(s3d.material(s3d.box("brow_ridge", 340, 40, 60), *ROCK), y=-20, z=330)
    parts.append(brow)
    for sx in (-1, 1):
        cheek = s3d.at(s3d.material(s3d.box(f"cheekbone_{sx}", 90, 40, 120), *ROCK), x=sx * 130, y=-20, z=120)
        parts.append(cheek)
        horn = s3d.at(s3d.material(s3d.wedge(f"horn_{sx}", 70, 60, 120), *ROCK), x=sx * 170, y=-10, z=420)
        parts.append(horn)

    # open mouth aperture with three protruding dart tips
    mouth = s3d.at(s3d.material(s3d.box("mouth_aperture", 200, 60, 110), "rock", "#1E2024"), y=-10, z=150)
    parts.append(mouth)
    with s3d.facets(8):
        for i, dx in enumerate((-60, 0, 60)):
            dart = s3d.at(s3d.material(s3d.cone(f"dart_tip_{i}", 26, 90, d2=6), *STEEL), x=dx, y=-40, z=205, rx=90)
            parts.append(dart)
    return s3d.assembly("crypt_wall_dart_mask", *parts)
