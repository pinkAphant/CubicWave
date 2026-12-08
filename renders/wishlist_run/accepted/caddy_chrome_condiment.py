"""Wire chrome diner condiment caddy holding red ketchup and yellow mustard squeeze bottles."""
import sand3d as s3d

CHROME = ("chrome", "#C4CCD4")
KETCHUP = ("plastic", "#C43228")
MUSTARD = ("plastic", "#E8B828")


def build():
    parts = []
    # Wire chrome base tray (180 x 160 x 12 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("caddy_base_tray", 180, 160, 12), *CHROME), z=0))

    # Wire chrome perimeter rails (z=12..100)
    for name, rx, ry, rw, rd in [
        ("rail_front", 0, -76, 180, 8),
        ("rail_back", 0, 76, 180, 8),
        ("rail_left", -86, 0, 8, 144),
        ("rail_right", 86, 0, 8, 144),
    ]:
        parts.append(s3d.at(s3d.material(s3d.box(name, rw, rd, 88), *CHROME), x=rx, y=ry, z=12))

    # Red ketchup squeeze bottle (left)
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("ketchup_bottle", 56, 140), *KETCHUP), x=-42, y=0, z=12))
        parts.append(s3d.at(s3d.material(s3d.cone("ketchup_nozzle", 44, 36, d2=10), *KETCHUP), x=-42, y=0, z=152))

        # Yellow mustard squeeze bottle (right)
        parts.append(s3d.at(s3d.material(s3d.cylinder("mustard_bottle", 56, 140), *MUSTARD), x=42, y=0, z=12))
        parts.append(s3d.at(s3d.material(s3d.cone("mustard_nozzle", 44, 36, d2=10), *MUSTARD), x=42, y=0, z=152))

    return s3d.assembly("caddy_chrome_condiment", *parts)
