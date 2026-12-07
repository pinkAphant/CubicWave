"""Glossy emerald ceramic seated decorative frog figurine on a lily-pad coaster."""
import sand3d as s3d

LILY = ("ceramic", "#5C9E54")
EMERALD = ("ceramic", "#368A57")
CREAM = ("ceramic", "#EAE2CC")
GOLD = ("ceramic", "#E0B23A")


def build():
    parts = []

    # Thick notched leaf-green ceramic lily-pad coaster base at z=0 (144 x 152 x 20 mm)
    with s3d.facets(8):
        pad_raw = s3d.at(
            s3d.material(s3d.extrude("lily_pad_base", s3d.ellipse(144, 156), 20), *LILY),
            x=0,
            y=0,
            z=0,
        )
        notch = s3d.at(
            s3d.box("lily_pad_notch", 24, 48, 28),
            x=0,
            y=-58,
            z=-4,
        )
        lily_pad = s3d.cut(pad_raw, notch)
        parts.append(lily_pad)

    # Seated emerald ceramic frog with tucked haunches, upright front legs, cream belly
    with s3d.facets(6):
        body = s3d.at(
            s3d.material(s3d.dome("frog_body", 84, 78), *EMERALD),
            x=0,
            y=6,
            z=18,
        )
        belly = s3d.at(
            s3d.material(s3d.sphere("frog_cream_belly", 56), *CREAM),
            x=0,
            y=-16,
            z=28,
        )
        head = s3d.at(
            s3d.material(s3d.box("frog_head", 74, 58, 42), *EMERALD),
            x=0,
            y=-14,
            z=82,
        )
        parts.extend([body, belly, head])

        for sx in (-1, 1):
            haunch = s3d.at(
                s3d.material(s3d.sphere(f"frog_haunch_{sx}", 48), *EMERALD),
                x=sx * 36,
                y=18,
                z=18,
            )
            front_leg = s3d.at(
                s3d.material(s3d.cylinder(f"frog_front_leg_{sx}", 18, 60), *EMERALD),
                x=sx * 26,
                y=-28,
                z=14,
            )
            brow = s3d.at(
                s3d.material(s3d.sphere(f"frog_eye_brow_{sx}", 24), *EMERALD),
                x=sx * 22,
                y=-24,
                z=116,
            )
            eye = s3d.at(
                s3d.material(s3d.sphere(f"frog_gold_eye_{sx}", 14), *GOLD),
                x=sx * 22,
                y=-32,
                z=122,
            )
            parts.extend([haunch, front_leg, brow, eye])

    return s3d.assembly("decor_figurine_ceramic_frog", *parts)
