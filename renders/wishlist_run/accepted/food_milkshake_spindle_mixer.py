"""1950s retro chrome-and-mint single-spindle diner milkshake mixer."""
import sand3d as s3d

MINT = ("painted_metal", "#76C7B7")
CHROME = ("chrome", "#DCE2E8")
CUP = ("chrome", "#D0D6DC")
RUBBER = ("rubber", "#22252A")


def build():
    parts = []
    with s3d.facets(8):
        # Die-cast base foot (180 x 210 x 36)
        base = s3d.at(
            s3d.material(s3d.box("mixer_base_foot", 180, 210, 36), *MINT),
            z=0,
        )
        # Rear vertical column
        column = s3d.at(
            s3d.material(s3d.box("mixer_rear_column", 110, 76, 340), *MINT),
            y=62,
            z=36,
        )
        # Overhanging die-cast head
        head = s3d.at(
            s3d.material(s3d.box("mixer_head", 124, 196, 104), *MINT),
            y=8,
            z=376,
        )
        # Chrome spindle shaft + fluted malt cup + rubber foot pad
        shaft = s3d.at(
            s3d.material(s3d.cylinder("chrome_agitator_shaft", 16, 120), *CHROME),
            y=-36,
            z=260,
        )
        cup = s3d.at(
            s3d.material(s3d.cone("fluted_malt_cup", 76, 140, d2=108), *CUP),
            y=-36,
            z=120,
        )
        pad = s3d.at(
            s3d.material(s3d.cylinder("cup_rubber_pad", 84, 16), *RUBBER),
            y=-36,
            z=104,
        )
        parts.extend([base, column, head, shaft, cup, pad])

    return s3d.assembly("food_milkshake_spindle_mixer", *parts)
