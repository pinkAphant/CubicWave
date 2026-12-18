"""Faceted steel off-road winch bumper with electric winch drum, D-shackles, and bullbar hoop."""
import sand3d as s3d

STEEL = ("painted_metal", "#2C3034")
DRUM = ("steel", "#484E54")
SHACKLE = ("painted_metal", "#C82824")

W, D, H = 1840, 440, 480


def build():
    parts = []
    # Angled plate bumper seated at z=0
    bumper = s3d.at(s3d.material(s3d.box("winch_bumper_plate", 1840, 120, 220), *STEEL), y=-100, z=0)
    parts.append(bumper)

    # Central electric winch drum + fairlead housing
    housing = s3d.at(s3d.material(s3d.box("winch_housing", 420, 180, 240), *STEEL), y=-140, z=120)
    with s3d.facets(10):
        drum = s3d.at(s3d.material(s3d.cylinder("winch_drum", 160, 320), *DRUM), x=-160, y=-160, z=240, ry=90)
    parts.extend([housing, drum])

    # Twin red D-shackles
    for sx in (-360, 360):
        shackle = s3d.at(s3d.material(s3d.box(f"d_shackle_{sx}", 44, 24, 90), *SHACKLE), x=sx, y=-164, z=40)
        parts.append(shackle)

    # Bullbar hoop (<= 12-gon)
    with s3d.facets(8):
        for sx in (-680, 680):
            post = s3d.at(s3d.material(s3d.cylinder(f"bullbar_post_{sx}", 48, 360), *STEEL), x=sx, y=-100, z=220)
            parts.append(post)
        top_bar = s3d.at(s3d.material(s3d.cylinder("bullbar_top", 48, 1360), *STEEL), x=-680, y=-100, z=456, ry=90)
        parts.append(top_bar)

    return s3d.assembly("mod_offroad_winch_bumper", *parts)
