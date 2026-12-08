"""Compartmentalized oak gift-wrapping caddy with tape, shears, twine, and bows."""
import sand3d as s3d

OAK = ("oak", "#9C6B3B")
RED = ("plastic", "#C92A2A")
CHROME = ("chrome", "#DCE2E8")
TWINE = ("fabric", "#D4B886")
GOLD = ("brass", "#E0B43E")

W, D, H = 320, 210, 145


def build():
    parts = []
    # Open oak tray (320 x 210 x 48)
    tray_outer = s3d.at(s3d.material(s3d.box("caddy_tray", W, D, 48), *OAK), z=0)
    tray_cav = s3d.at(s3d.box("caddy_cavity", W - 24, D - 24, 40), z=12)
    parts.append(s3d.cut(tray_outer, tray_cav))

    # Heavy red tape dispenser seated in left compartment
    with s3d.facets(8):
        tape_base = s3d.at(s3d.material(s3d.box("tape_dispenser_base", 110, 76, 24), *RED), x=-88, y=-48, z=12)
        tape_roll = s3d.at(s3d.material(s3d.cylinder("tape_roll", 68, 42), *RED), x=-88, y=-48, z=36)
        parts.extend([tape_base, tape_roll])

    # Chrome shears lying across right compartment
    shears_blade = s3d.at(s3d.material(s3d.box("shears_blade", 110, 14, 10), *CHROME), x=68, y=42, z=12)
    shears_handle = s3d.at(s3d.material(s3d.box("shears_handle", 64, 28, 12), *CHROME), x=68, y=68, z=12)
    parts.extend([shears_blade, shears_handle])

    # Twine cone & star bows in center
    with s3d.facets(8):
        twine_cone = s3d.at(s3d.material(s3d.cone("twine_cone", 48, 72, d2=16), *TWINE), x=18, y=-42, z=12)
        parts.append(twine_cone)

    for i, bx in enumerate((10, 52, 94)):
        bow = s3d.at(s3d.material(s3d.box(f"star_bow_{i}", 34, 34, 16), *GOLD), x=bx, y=12, z=12)
        parts.append(bow)

    return s3d.assembly("xmas_gift_tag_station_caddy", *parts)
