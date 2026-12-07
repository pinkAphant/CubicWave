"""prop_treasure_chest: 900 x 600 x 700 mm Runescape-ish plank treasure chest.

Four courses of oak wall planks, a three-board floor, iron bands and a brass lock
plate sit below a five-step barrel lid. The whole multi-material lid is one moving
body: lid_hinge is revolute about -X, 0..105 degrees, anchored by name on the back
wall's top plank (`body`, bbox +Y+Z). The exporter supplies lid_hinge open/close
STEP animations and its KHR_interactivity select toggle.
"""
import sand3d as s3d

W, D, H = 900, 600, 700
BODY_H = 500

OAK = ("oak", "#8F512B")
OAK_LIGHT = ("oak", "#A86436")
OAK_DARK = ("oak", "#774022")
IRON = ("painted_metal", "#34383E")
BRASS = ("brass", "#C59A45")
KEYHOLE = ("painted_metal", "#17191C")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 34.0, "lid_hinge": 9.0},
    "colliderMode": "box",
    "root_extras": {
        "propRole": "treasure_chest",
        "socketType": "floor",
        "contactDots": [],
    },
}


def _box(name, w, d, h, mat, x=0, y=0, z=0):
    """One placed, explicitly dressed primitive; all dimensions are integer mm."""
    part = s3d.at(s3d.box(name, w, d, h), x=x, y=y, z=z)
    return s3d.material(part, *mat)


def build():
    body_parts = []

    # Three separate floor boards. Six-millimetre seams keep the plank read.
    for i, y in enumerate((-194, 0, 194)):
        body_parts.append(_box(f"floor_plank_{i}", 900, 188, 48,
                               OAK_DARK if i == 1 else OAK, y=y))

    # Front and back are four horizontal courses. The named back-top plank is
    # both the dynamic root and the real mesh anchor for the lid's hinge.
    courses = (0, 126, 252, 378)
    for face, y in (("front", -274), ("back", 274)):
        for i, z in enumerate(courses):
            name = "body" if face == "back" and i == 3 else f"{face}_plank_{i}"
            mat = OAK_LIGHT if i % 2 else OAK
            body_parts.append(_box(name, 900, 28, 122, mat, y=y, z=z))

    # Side courses meet the front/back inner faces without covering their end grain.
    for face, x in (("left", -436), ("right", 436)):
        for i, z in enumerate(courses):
            body_parts.append(_box(f"{face}_plank_{i}", 28, 520, 122,
                                   OAK_LIGHT if i % 2 else OAK_DARK, x=x, z=z))

    # Two iron straps on each broad face; their outer faces set Y = +/-300.
    for x, side in ((-290, "l"), (290, "r")):
        for face, y in (("front", -294), ("back", 294)):
            body_parts.append(_box(f"{face}_band_{side}", 76, 12, 500,
                                   IRON, x=x, y=y))

    # A little brass lock plate with a chunky two-box keyhole.
    body_parts.append(_box("lock_plate", 132, 16, 156, BRASS, y=-288, z=296))
    body_parts.append(_box("keyhole_stem", 16, 4, 36, KEYHOLE, y=-298, z=316))
    body_parts.append(_box("keyhole_top", 36, 4, 24, KEYHOLE, y=-298, z=352))

    # Five long lid boards make a deliberately stepped, low-poly barrel crown.
    # Their wood stops 12 mm below the iron straps, so no coplanar top faces.
    lid_parts = []
    ys = (-240, -120, 0, 120, 240)
    wood_tops = (578, 648, 688, 648, 578)
    crown_tops = (590, 660, 700, 660, 590)
    for i, (y, top) in enumerate(zip(ys, wood_tops)):
        lid_parts.append(_box(f"lid_plank_{i}", 900, 120, top - BODY_H,
                              OAK_LIGHT if i % 2 else OAK, y=y, z=BODY_H))
    for x, side in ((-290, "l"), (290, "r")):
        for i, (y, wood_top, top) in enumerate(zip(ys, wood_tops, crown_tops)):
            lid_parts.append(_box(f"lid_band_{side}_{i}", 80, 120, top - wood_top,
                                  IRON, x=x, y=y, z=wood_top))

    # The hasp belongs to the lid and swings away from the fixed lock plate.
    lid_parts.append(_box("lid_hasp", 64, 12, 140, BRASS, y=-294, z=420))

    chest_body = s3d.group("chest_body", *body_parts)
    lid = s3d.group("lid", *lid_parts)
    back_top = next(p for p in body_parts if p.name == "body")
    s3d.joint("lid_hinge", lid, on=s3d.bbox(back_top, "+Y+Z"),
              kind="revolute", axis="-X", range=(0, 105))
    return s3d.assembly("prop_treasure_chest", chest_body, lid)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_treasure_chest.glb")
