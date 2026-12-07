"""Curious upright raccoon standing on its hind legs sniffing upward at z=0 (260x480x560mm)."""
import sand3d as s3d

FUR_GREY = ("fabric", "#7A746E")
RING_LIGHT = ("fabric", "#B8B4AE")
VELVET_BLK = ("velvet", "#222428")
EYE_BLK = ("glossy_plastic", "#121416")


def build():
    parts = []
    # Two flat hind feet at z=0
    parts.append(s3d.at(s3d.material(s3d.box("hind_foot_l", 64, 120, 28), *VELVET_BLK), x=-64, y=64, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("hind_foot_r", 64, 120, 28), *VELVET_BLK), x=64, y=64, z=0))

    # Broad grey-brown faceted rump & plump upright belly torso (z=24..400)
    with s3d.facets(8):
        b_secs = [
            s3d.at(s3d.ellipse(250, 210), y=0, z=24),
            s3d.at(s3d.ellipse(260, 220), y=10, z=150),
            s3d.at(s3d.ellipse(200, 180), y=20, z=280),
            s3d.at(s3d.ellipse(150, 140), y=30, z=396),
        ]
        parts.append(s3d.material(s3d.loft("raccoon_torso", *b_secs), *FUR_GREY))

    # Thick 7-ring striped tail braced on z=0 as a solid tripod (y=-60..-340 -> total Y = 480 mm)
    with s3d.facets(6):
        for i in range(7):
            mat = VELVET_BLK if (i % 2 == 0) else RING_LIGHT
            dia = 96 - i * 6
            ry_pos = -60 - i * 38
            ring = s3d.material(s3d.cylinder(f"tail_ring_{i+1}", dia, 44), *mat)
            parts.append(s3d.at(ring, y=ry_pos, z=dia // 2, rx=90))

    # Twin small dark forepaws held tucked against chest
    parts.append(s3d.at(s3d.material(s3d.box("forepaw_left", 44, 56, 44), *VELVET_BLK), x=-54, y=104, z=280))
    parts.append(s3d.at(s3d.material(s3d.box("forepaw_right", 44, 56, 44), *VELVET_BLK), x=54, y=104, z=280))

    # Head, upturned snout, bandit eye mask, rounded ears reaching z=560
    parts.append(s3d.at(s3d.material(s3d.box("raccoon_head", 136, 110, 100), *FUR_GREY), y=34, z=370))
    parts.append(s3d.at(s3d.material(s3d.wedge("raccoon_snout", 66, 72, 54, top=14), *RING_LIGHT), y=108, z=390))
    parts.append(s3d.at(s3d.material(s3d.box("bandit_mask", 142, 34, 34), *VELVET_BLK), y=76, z=416))
    parts.append(s3d.at(s3d.material(s3d.box("eye_left", 14, 14, 14), *EYE_BLK), x=-32, y=88, z=426))
    parts.append(s3d.at(s3d.material(s3d.box("eye_right", 14, 14, 14), *EYE_BLK), x=32, y=88, z=426))
    parts.append(s3d.at(s3d.material(s3d.box("ear_left", 34, 26, 92), *FUR_GREY), x=-46, y=30, z=468))
    parts.append(s3d.at(s3d.material(s3d.box("ear_right", 34, 26, 92), *FUR_GREY), x=46, y=30, z=468))

    return s3d.assembly("wild_raccoon_standing", *parts)
