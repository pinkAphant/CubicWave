"""Adjustable wooden pet ramp for sofa/bed access with ribbed traction carpet."""
import sand3d as s3d

OAK = ("oak", "#9C6B3B")
CARPET = ("fabric", "#585E66")


def build():
    parts = []
    # Left & right A-frame side support cheeks (420 mm wide)
    for side, sx in [("left", -495), ("right", 495)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"cheek_{side}", 24, 420, 480), *OAK), x=sx, z=0))

    # Sloped oak ramp deck (z = 40..480)
    parts.append(s3d.at(s3d.material(s3d.box("ramp_deck", 966, 410, 36), *OAK), z=40))

    # Ribbed traction carpet mat on top of ramp deck
    parts.append(s3d.at(s3d.material(s3d.box("carpet_mat", 960, 390, 16), *CARPET), z=76))
    for i in range(6):
        parts.append(s3d.at(s3d.material(s3d.box(f"carpet_rib_{i}", 950, 18, 10), *CARPET), x=0, y=-150 + i * 60, z=92))

    return s3d.assembly("pet_dog_ramp_folding_carpet", *parts)
