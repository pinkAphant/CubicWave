"""Bony skeleton hand holding 3 dripping blood-red taper candles."""
import sand3d as s3d

BONE = ("ceramic", "#e5e0d5")
BLOOD = ("ceramic", "#dc2626")
FLAME = ("light", "#ffb84d")


def build():
    parts = []
    with s3d.facets(8):
        # Articulated wrist cuff seated at z=0
        cuff = s3d.at(s3d.material(s3d.cylinder("wrist_cuff", 76, 48), *BONE), z=0)
        parts.append(cuff)

        # Palm block
        palm = s3d.at(s3d.material(s3d.box("skeletal_palm", 110, 48, 96), *BONE), z=44)
        parts.append(palm)

        # 5 phalangeal fingers gripping center (3 fingers) + outer (2 fingers)
        for idx, fx in enumerate((-42, -14, 14, 42)):
            finger = s3d.at(
                s3d.material(s3d.cylinder(f"finger_{idx}", 20, 76), *BONE),
                x=fx,
                y=-34,
                z=108,
                rx=-18,
            )
            parts.append(finger)

        thumb = s3d.at(
            s3d.material(s3d.cylinder("thumb_phalange", 22, 68), *BONE),
            x=-56,
            y=-10,
            z=96,
            ry=24,
        )
        parts.append(thumb)

        # 3 blood-drip taper candles held in fingers
        for idx, (cx, cy, ch) in enumerate(((-36, 0, 110), (0, 0, 136), (36, 0, 110))):
            with s3d.facets(8):
                candle = s3d.at(
                    s3d.material(s3d.cylinder(f"blood_taper_{idx}", 24, ch), *BLOOD),
                    x=cx,
                    y=cy,
                    z=120,
                )
                flame = s3d.at(
                    s3d.material(s3d.cone(f"candle_flame_{idx}", 16, 28), *FLAME),
                    x=cx,
                    y=cy,
                    z=120 + ch,
                )
                parts.extend([candle, flame])

    return s3d.assembly("hallow_skeleton_hand_candelabra", *parts)
