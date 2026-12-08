"""Viking mead drinking horn stand with twin horns and brass bands."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
HORN = ("plastic", "#DFD8C4")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Carved oak cradle base seated at z=0
    base = s3d.at(s3d.material(s3d.box("oak_cradle_base", 420, 260, 44), *OAK), z=0)
    parts.append(base)

    # Twin curved drinking horns resting in cradle notches
    with s3d.facets(10):
        for side, hx in [("left", -110), ("right", 110)]:
            horn = s3d.at(
                s3d.material(s3d.cone(f"drinking_horn_{side}", 76, 320, d2=22), *HORN),
                x=hx,
                y=-40,
                z=44,
                rx=-18,
            )
            band = s3d.at(
                s3d.material(s3d.cylinder(f"brass_rim_band_{side}", 84, 24), *BRASS),
                x=hx,
                y=-138,
                z=330,
                rx=-18,
            )
            parts.extend([horn, band])

    return s3d.assembly("tavern_mead_horn_stand", *parts)
