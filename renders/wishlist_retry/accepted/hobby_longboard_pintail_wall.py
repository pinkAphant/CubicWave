"""Cruiser pintail longboard standing on a wooden tail dock."""
import sand3d as s3d

OAK = ("oak", "#b5733a")
ALU = ("aluminium", "#23262c")
RUBBER = ("rubber", "#ff924c")


def build():
    parts = []
    with s3d.facets(8):
        # Wooden tail dock at z=0 (280 x 260 x 36)
        dock = s3d.at(s3d.material(s3d.box("tail_dock", 280, 260, 36), *OAK), z=0)
        parts.append(dock)

        # 4 wide orange rubber wheels (70 mm dia, z=36..106)
        for wx in (-110, 110):
            for wy in (-75, 75):
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"wheel_{wx}_{wy}", 70, 42), *RUBBER),
                    x=wx,
                    y=wy,
                    z=36,
                    ry=90,
                )
                parts.append(wheel)

        # Reverse-kingpin aluminium trucks connecting wheels to deck
        for ty in (-75, 75):
            base = s3d.at(s3d.material(s3d.box(f"truck_base_{ty}", 240, 44, 18), *ALU), y=ty, z=60)
            hanger = s3d.at(s3d.material(s3d.box(f"truck_hanger_{ty}", 260, 28, 28), *ALU), y=ty, z=78)
            parts.extend([base, hanger])

        # Striped oak deck (z=106..132)
        deck = s3d.at(s3d.material(s3d.box("longboard_deck", 260, 960, 26), *OAK), z=106)
        parts.append(deck)

        # Nose kicktail fin standing upright to z=1080
        nose_fin = s3d.at(s3d.material(s3d.box("nose_fin", 240, 36, 948), *OAK), y=440, z=132)
        parts.append(nose_fin)

    return s3d.assembly("hobby_longboard_pintail_wall", *parts)
