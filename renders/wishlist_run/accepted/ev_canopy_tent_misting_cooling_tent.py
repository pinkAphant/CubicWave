"""Open steel-frame misting cooling canopy with brass nozzle ring and barrel fan."""
import sand3d as s3d

STEEL = ("steel", "#C4CCD4")
BRASS = ("brass", "#D4A83A")
FABRIC = ("fabric", "#2E6E8E")
FAN_DARK = ("painted_metal", "#23282D")

WIDTH = 2400
DEPTH = 2400
HEIGHT = 2600


def build():
    parts = []
    # 4 corner steel posts (2400 x 2400)
    for name, px, py in [
        ("post_fl", -1160, -1160),
        ("post_fr", 1160, -1160),
        ("post_bl", -1160, 1160),
        ("post_br", 1160, 1160),
    ]:
        parts.append(s3d.at(s3d.material(s3d.box(name, 80, 80, 2240), *STEEL), x=px, y=py, z=0))

    # Top perimeter steel beams at z=2240..2320
    parts.append(s3d.at(s3d.material(s3d.box("beam_front", 2400, 80, 80), *STEEL), y=-1160, z=2240))
    parts.append(s3d.at(s3d.material(s3d.box("beam_back", 2400, 80, 80), *STEEL), y=1160, z=2240))
    parts.append(s3d.at(s3d.material(s3d.box("beam_left", 80, 2240, 80), *STEEL), x=-1160, z=2240))
    parts.append(s3d.at(s3d.material(s3d.box("beam_right", 80, 2240, 80), *STEEL), x=1160, z=2240))

    # Pitched fabric canopy roof (z=2320..2600)
    with s3d.facets(4):
        roof = s3d.material(s3d.cone("canopy_roof", 3394, 280, d2=120), *FABRIC)
        parts.append(s3d.at(roof, z=2320))

    # Brass nozzle ring under front beam
    with s3d.facets(12):
        nozzle_ring = s3d.material(s3d.torus("brass_nozzle_ring", 2200, 36), *BRASS)
        parts.append(s3d.at(nozzle_ring, y=-1160, z=2180))

    # Mounted barrel oscillating fan on back-right post
    with s3d.facets(12):
        fan_motor = s3d.material(s3d.cylinder("fan_motor", 140, 180), *FAN_DARK)
        parts.append(s3d.at(fan_motor, x=1040, y=1040, z=1720, ry=90))
        fan_cage = s3d.material(s3d.cylinder("fan_cage", 320, 60), *STEEL)
        parts.append(s3d.at(fan_cage, x=860, y=1040, z=1720, ry=90))

    return s3d.assembly("ev_canopy_tent_misting_cooling_tent", *parts)
