"""Matched pair of heavy 3-ton automotive ratcheting jack stands."""
import sand3d as s3d

ORANGE = ("painted_metal", "#E2641E")
DARK_STEEL = ("steel", "#363B42")

W, D, H = 480, 240, 380


def build():
    parts = []
    # Low-profile steel connecting bar at z=4..16 so both stands form one connected floor asset
    tie_bar = s3d.at(s3d.material(s3d.box("stand_pair_tie_bar", 260, 24, 12), *DARK_STEEL), x=0, y=0, z=4)
    parts.append(tie_bar)

    for side, cx in (("left", -125), ("right", 125)):
        # Truncated 4-leg pyramidal safety-orange welded steel base (230 x 240 x 240)
        bot_rect = s3d.at(s3d.rect(224, 234), z=10)
        top_rect = s3d.at(s3d.rect(76, 76), z=250)
        pyramid = s3d.loft(f"stand_pyramid_base_{side}", bot_rect, top_rect)
        pyramid = s3d.at(s3d.material(pyramid, *ORANGE), x=cx, y=0)
        parts.append(pyramid)

        # 4 welded foot pads at z=0 .. 16
        for idx, (fx, fy) in enumerate(((-96, -100), (96, -100), (-96, 100), (96, 100))):
            pad = s3d.at(
                s3d.material(s3d.box(f"foot_pad_{side}_{idx+1}", 38, 38, 16), *ORANGE),
                x=cx + fx, y=fy, z=0,
            )
            parts.append(pad)

        # Notched dark-steel ratcheting center post (z=240..366) + U-saddle head (z=360..380)
        post = s3d.at(s3d.material(s3d.box(f"ratchet_post_{side}", 42, 42, 130), *DARK_STEEL), x=cx, y=0, z=240)
        saddle_base = s3d.at(s3d.material(s3d.box(f"saddle_base_{side}", 92, 54, 16), *DARK_STEEL), x=cx, y=0, z=356)
        saddle_l = s3d.at(s3d.material(s3d.box(f"saddle_horn_l_{side}", 16, 46, 20), *DARK_STEEL), x=cx - 34, y=0, z=360)
        saddle_r = s3d.at(s3d.material(s3d.box(f"saddle_horn_r_{side}", 16, 46, 20), *DARK_STEEL), x=cx + 34, y=0, z=360)
        pawl = s3d.at(s3d.material(s3d.box(f"locking_pawl_{side}", 32, 18, 42), *DARK_STEEL), x=cx + 36, y=0, z=226, ry=-20)
        parts.extend([post, saddle_base, saddle_l, saddle_r, pawl])

    return s3d.assembly("garage_jack_stand_pair", *parts)
