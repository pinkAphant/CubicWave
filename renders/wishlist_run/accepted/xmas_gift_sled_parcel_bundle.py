"""Decorative wooden sled piled with wrapped parcels seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#8B5A2B")
STEEL = ("steel", "#2C3036")
RED = ("fabric", "#C92A2A")
GREEN = ("fabric", "#2E6F40")
TWINE = ("fabric", "#D4B886")


def build():
    parts = []
    # Twin steel runners at z=0
    for side, sx in [("left", -1), ("right", 1)]:
        runner = s3d.at(
            s3d.material(s3d.box(f"sled_runner_{side}", 22, 240, 18), *STEEL),
            x=sx * 170,
            z=0,
        )
        parts.append(runner)

    # Oak slatted sled deck at z=18
    deck = s3d.at(
        s3d.material(s3d.box("sled_oak_deck", 380, 240, 24), *OAK),
        z=18,
    )
    parts.append(deck)

    # Oak side rails & front curved-up nose
    for side, sx in [("left", -1), ("right", 1)]:
        rail = s3d.at(
            s3d.material(s3d.box(f"sled_side_rail_{side}", 20, 220, 48), *OAK),
            x=sx * 180,
            z=42,
        )
        parts.append(rail)

    nose = s3d.at(
        s3d.material(s3d.box("sled_front_nose", 380, 24, 64), *OAK),
        y=-118,
        z=42,
    )
    parts.append(nose)

    # 3 tied fabric gift boxes lashed with twine
    boxes = [
        ("red_box_1", 150, 130, 110, -85, 20, RED),
        ("green_box_2", 140, 120, 100, 85, 25, GREEN),
        ("red_box_3", 120, 110, 90, 0, -10, RED),
    ]
    for name, w, d, h, bx, by, mat in boxes:
        box = s3d.at(
            s3d.material(s3d.box(name, w, d, h), *mat),
            x=bx,
            y=by,
            z=42,
        )
        parts.append(box)

    # Twine lashings across the parcels
    for idx, tx in enumerate([-85, 85]):
        twine = s3d.at(
            s3d.material(s3d.box(f"twine_lashing_{idx}", 14, 140, 12), *TWINE),
            x=tx,
            y=20,
            z=140,
        )
        parts.append(twine)

    return s3d.assembly("xmas_gift_sled_parcel_bundle", *parts)
