"""Seated bobblehead puppy on a steel spring neck."""
import sand3d as s3d

WIDTH = 78
DEPTH = 92
HEIGHT = 134
BASE_H = 12
BODY_H = 42
HEAD_H = 48
SPRING_H = 32

CERAMIC = ("ceramic", "#B87A48")
HEAD_CERAMIC = ("ceramic", "#D49A6A")
STEEL = ("steel", "#A8B0B8")
PLASTIC = ("plastic", "#2C3038")


def build():
    parts = []
    with s3d.facets(12):
        base = s3d.at(s3d.material(s3d.cylinder("puppy_disc_base", WIDTH, BASE_H), *PLASTIC), z=0)
        body = s3d.at(s3d.material(s3d.cylinder("puppy_body", 58, BODY_H), *CERAMIC), z=BASE_H)
        parts.extend([base, body])

    with s3d.facets(8):
        spring = s3d.at(s3d.material(s3d.cylinder("steel_spring_neck", 14, SPRING_H), *STEEL), z=BASE_H + BODY_H)
        head = s3d.at(s3d.material(s3d.cylinder("oversized_puppy_head", 68, HEAD_H), *HEAD_CERAMIC), z=BASE_H + BODY_H + SPRING_H)
        parts.extend([spring, head])

    # Snout protruding forward (-Y)
    snout = s3d.at(s3d.material(s3d.box("puppy_snout", 28, 24, 20), *HEAD_CERAMIC), y=-34, z=BASE_H + BODY_H + SPRING_H + 10)
    parts.append(snout)

    # Floppy ears on +/-X sides
    for side, sx in [("left", -1), ("right", 1)]:
        ear = s3d.at(s3d.material(s3d.box(f"puppy_ear_{side}", 10, 20, 28), *CERAMIC), x=sx * 34, z=BASE_H + BODY_H + SPRING_H + 10)
        parts.append(ear)

    # Rear tail nub (+Y)
    tail = s3d.at(s3d.material(s3d.box("puppy_tail", 16, 16, 16), *CERAMIC), y=32, z=BASE_H + 10)
    parts.append(tail)

    # Front paws resting on the base
    for side, sx in [("left", -1), ("right", 1)]:
        paw = s3d.at(s3d.material(s3d.box(f"puppy_paw_{side}", 16, 20, 16), *CERAMIC), x=sx * 16, y=-24, z=BASE_H)
        parts.append(paw)

    s3d.joint("bobble_neck_spring", head, on=s3d.bbox(spring, "+Z"), kind="revolute", axis="X", range=(-25, 25))
    return s3d.assembly("bobblehead_dog_spring", *parts)
