"""Mini crafting hot-glue gun standing on its fold-down chrome wire rest."""
import sand3d as s3d

BLUE = ("plastic", "#2E68A8")
ORANGE = ("plastic", "#E86A28")
CHROME = ("chrome", "#D4DAE0")
BRASS = ("brass", "#D6B04A")
GLUE = ("plastic", "#F4F4EE")


def build():
    parts = []
    # Fold-down chrome wire rest seated flush at z=0
    rest = s3d.at(s3d.material(s3d.box("chrome_wire_rest", 110, 58, 10), *CHROME), x=20, z=0)
    parts.append(rest)

    # Blue pistol-grip body + barrel
    grip = s3d.at(s3d.material(s3d.box("pistol_grip", 28, 24, 76), *BLUE), x=42, z=10)
    body = s3d.at(s3d.material(s3d.box("gun_body", 118, 34, 44), *BLUE), x=12, z=86)
    parts.extend([grip, body])

    # Orange trigger
    trigger = s3d.at(s3d.material(s3d.box("orange_trigger", 12, 14, 24), *ORANGE), x=22, z=62)
    parts.append(trigger)

    # Brass nozzle + protruding glue stick
    with s3d.facets(8):
        nozzle = s3d.at(s3d.material(s3d.cone("brass_nozzle", 22, 28, d2=8), *BRASS), x=-47, z=108, ry=-90)
        glue_stick = s3d.at(s3d.material(s3d.cylinder("glue_stick", 12, 48), *GLUE), x=71, z=108, ry=90)
        parts.extend([nozzle, glue_stick])

    return s3d.assembly("hot_glue_gun_stand", *parts)
