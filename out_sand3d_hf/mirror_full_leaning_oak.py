"""Full-length wall-leaning oak floor mirror angled back at 8 degrees."""
import math
import sand3d as s3d

WIDTH = 660
FRAME_BORDER = 64
FRAME_THICK = 46
TILT_DEG = 7.0
FRAME_H = 1746
GLASS_W = WIDTH - 2 * FRAME_BORDER
GLASS_H = FRAME_H - 2 * FRAME_BORDER
GLASS_T = 12
BACKER_T = 12
PAD_H = 10

OAK = ("oak", "#A57848")
RUBBER = ("rubber", "#25282C")
GLASS = ("glass", "#D6E4EC")
BIRCH = ("birch", "#D8C6A8")


def build():
    # Build frame via cut so it is a single solid with chamfered edges
    outer = s3d.chamfer(s3d.box("frame_outer", WIDTH, FRAME_THICK, FRAME_H), 4)
    inner_cut = s3d.at(s3d.box("frame_cut", GLASS_W, FRAME_THICK + 20, GLASS_H), x=0, y=0, z=FRAME_BORDER)
    oak_frame = s3d.material(s3d.cut(outer, inner_cut), *OAK)
    oak_frame = s3d.at(oak_frame, x=0, y=0, z=PAD_H - 4, rx=-TILT_DEG)

    # Glass and backer overlap the frame rabbet so all parts are 0mm connected
    rad = math.radians(-TILT_DEG)
    glass_w = GLASS_W + 16
    glass_h = GLASS_H + 16
    glass = s3d.material(s3d.box("mirror_glass", glass_w, GLASS_T, glass_h), *GLASS)
    # Place at same tilted angle, slightly forward (-Y) and overlapping frame
    glass = s3d.at(
        glass,
        x=0,
        y=-6 * math.cos(rad) - (FRAME_BORDER - 8) * math.sin(rad),
        z=PAD_H - 4 + (FRAME_BORDER - 8) * math.cos(rad) - 6 * math.sin(rad),
        rx=-TILT_DEG,
    )

    backer = s3d.material(
        s3d.box("birch_backer", glass_w + 12, BACKER_T, glass_h + 12), *BIRCH
    )
    backer = s3d.at(
        backer,
        x=0,
        y=6 * math.cos(rad) - (FRAME_BORDER - 14) * math.sin(rad),
        z=PAD_H - 4 + (FRAME_BORDER - 14) * math.cos(rad) + 6 * math.sin(rad),
        rx=-TILT_DEG,
    )

    # Rubber floor pads seated at z=0 under the bottom rail (y=0)
    pad_l = s3d.at(
        s3d.material(s3d.box("rubber_pad_left", 70, 56, PAD_H), *RUBBER),
        x=-WIDTH // 2 + 60,
        y=0,
        z=0,
    )
    pad_r = s3d.at(
        s3d.material(s3d.box("rubber_pad_right", 70, 56, PAD_H), *RUBBER),
        x=WIDTH // 2 - 60,
        y=0,
        z=0,
    )

    return s3d.assembly("mirror_full_leaning_oak", pad_l, pad_r, oak_frame, glass, backer)
