"""Matte olive tactical box mod with rubber bumpers, steel guard ring, and glass tank."""
import sand3d as s3d

OLIVE = ("painted_metal", "#485842")
RUBBER = ("rubber", "#222529")
STEEL = ("steel", "#363b40")
GLASS = ("glass", "#d4eef4")

W, D, H = 26, 26, 136


def build():
    parts = []
    # Matte olive painted_metal body (26 x 26 x 104 at z=0)
    body = s3d.at(s3d.material(s3d.box("tactical_body", 26, 26, 104), *OLIVE), z=0)
    parts.append(body)

    # Rubber ribbed side bumpers (flush on -X/+X sides, protruding 4 mm on +/-Y)
    for side, sx in [("left", -1), ("right", 1)]:
        bumper = s3d.at(
            s3d.material(s3d.box(f"rubber_bumper_{side}", 4, 34, 96), *RUBBER),
            x=sx * 15,
            z=4,
        )
        parts.append(bumper)

    # Steel guard ring (48 x 48 x 12 at z=104..116)
    guard_ring = s3d.at(
        s3d.material(s3d.box("steel_guard_ring", 48, 48, 12), *STEEL),
        z=104,
    )
    parts.append(guard_ring)

    # Glass tank (d=44, h=20 at z=116..136)
    with s3d.facets(12):
        tank = s3d.at(
            s3d.material(s3d.cylinder("glass_tank", 44, 20), *GLASS),
            z=116,
        )
        parts.append(tank)

    return s3d.assembly("box_mod_matte_tactical", *parts)
