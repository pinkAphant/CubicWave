"""Water-Powered Trip Hammer 1240x720x1580 mm seated at z=0: heavy oak timber frame, steel cam axle, pivoted beam, and massive drop hammer head over an anvil block."""
import sand3d as s3d

OAK = ("oak", "#6B462A")
STEEL = ("steel", "#3A4048")
IRON = ("steel", "#2A2E34")


def build():
    parts = []
    # Twin upright timber posts + crossbeam frame
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}", 110, 110, 1480), *OAK), x=sx * 520, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crossbeam", 1240, 120, 110), *OAK), z=1470))
    parts.append(s3d.at(s3d.material(s3d.box("base_tie", 1160, 90, 90), *OAK), z=220))

    # Steel cam axle + pivoted beam + massive drop hammer head
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cam_axle", 90, 1160), *STEEL), x=-580, z=1180, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("trip_beam", 90, 90, 620), *OAK), x=220, z=860, ry=18))
    parts.append(s3d.at(s3d.material(s3d.box("hammer_head", 260, 200, 220), *STEEL), x=320, z=640))
    parts.append(s3d.at(s3d.material(s3d.box("anvil_block", 340, 260, 260), *IRON), x=320, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("anvil_face", 380, 220, 70), *STEEL), x=320, z=260))

    return s3d.assembly("smithy_power_trip_hammer", *parts)
