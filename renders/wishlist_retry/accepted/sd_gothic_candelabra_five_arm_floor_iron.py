"""Five-arm wrought-iron floor candelabra with five glowing drip candles."""
import sand3d as s3d

IRON = ("steel", "#22252A")
CERAMIC = ("ceramic", "#EAE4D3")
FLAME = ("light", "#FF9A2E")

WIDTH = 460
DEPTH = 460
HEIGHT = 1380


def build():
    parts = []
    # Three scrolled tripod feet at z=0..120
    with s3d.facets(8):
        for i in range(3):
            foot = s3d.wire("tripod_foot_%d" % i, [
                (0, 0, 120),
                (0, -160, 16),
                (0, -230, 16),
                (0, -230, 56),
            ], 24)
            parts.append(s3d.material(s3d.at(foot, rz=i * 120), *IRON))

    with s3d.facets(8):
        base_dish = s3d.at(s3d.cone("candelabra_base_dish", 220, 48, d2=90), z=90)
        stem = s3d.at(s3d.cylinder("fluted_central_stem", 48, 1020), z=138)
        knob = s3d.at(s3d.sphere("stem_knuckle", 84), z=620)
        parts.extend([
            s3d.material(base_dish, *IRON),
            s3d.material(stem, *IRON),
            s3d.material(knob, *IRON),
        ])

    # Four curved S-scroll arms + center = 5 candles
    with s3d.facets(6):
        for i in range(4):
            arm = s3d.wire("s_scroll_arm_%d" % i, [
                (0, 0, 620),
                (110, 0, 660),
                (190, 0, 760),
                (190, 0, 920),
            ], 18)
            parts.append(s3d.material(s3d.at(arm, rz=i * 90), *IRON))

    with s3d.facets(8):
        for i in range(5):
            if i < 4:
                cx = 190 if i == 0 else (-190 if i == 1 else 0)
                cy = 0 if i == 0 else (0 if i == 1 else (190 if i == 2 else -190))
                cz = 920
            else:
                cx, cy, cz = 0, 0, 1158

            drip = s3d.at(s3d.cylinder("drip_candle_%d" % i, 44, 120), x=cx, y=cy, z=cz)
            flame = s3d.at(s3d.cone("flame_tip_%d" % i, 24, 48, d2=0), x=cx, y=cy, z=cz + 120)
            parts.extend([
                s3d.material(drip, *CERAMIC),
                s3d.material(flame, *FLAME),
            ])

    return s3d.assembly("sd_gothic_candelabra_five_arm_floor_iron", *parts)
