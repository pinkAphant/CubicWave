"""Ready-to-drop under-tree cluster of 3 wrapped holiday gift boxes."""
import sand3d as s3d

NAVY = ("plastic", "#264B82")
GOLD = ("velvet", "#E3B543")
CRIMSON = ("plastic", "#C9322C")
CREAM = ("fabric", "#F4EFE4")


def _gift_box(prefix, w, d, h, box_mat, ribbon_mat, x=0, y=0, rz=0, bow_h=38):
    body = s3d.at(
        s3d.material(s3d.box(f"{prefix}_body", w, d, h), *box_mat),
        x=x,
        y=y,
        z=0,
        rz=rz,
    )
    rib_w = max(24, min(w, d) // 6)
    rib_x = s3d.at(
        s3d.material(s3d.box(f"{prefix}_ribbon_x", w + 16, rib_w, h + 6), *ribbon_mat),
        x=x,
        y=y,
        z=4,
        rz=rz,
    )
    rib_y = s3d.at(
        s3d.material(s3d.box(f"{prefix}_ribbon_y", rib_w, d + 16, h + 8), *ribbon_mat),
        x=x,
        y=y,
        z=4,
        rz=rz,
    )
    bow_l = s3d.at(
        s3d.material(s3d.box(f"{prefix}_bow_l", rib_w * 2, rib_w, bow_h), *ribbon_mat),
        x=x,
        y=y,
        z=h + 12,
        rz=rz + 25,
    )
    bow_r = s3d.at(
        s3d.material(s3d.box(f"{prefix}_bow_r", rib_w, rib_w * 2, bow_h - 6), *ribbon_mat),
        x=x,
        y=y,
        z=h + 14,
        rz=rz + 25,
    )
    return [body, rib_x, rib_y, bow_l, bow_r]


def build():
    # Large navy & gold rectangular box (x=-278..+48, y=-68..+198)
    large = _gift_box("large_navy", 310, 250, 290, NAVY, GOLD, x=-115, y=65, rz=0, bow_h=38)

    # Medium crimson & cream square box rotated 15 deg touching right side (x=+42..+282 -> span 560 mm)
    medium = _gift_box("med_crimson", 200, 200, 200, CRIMSON, CREAM, x=162, y=65, rz=15, bow_h=34)

    # Small peppermint-striped box tucked in front touching front face (y=-230..-60 -> span 440 mm)
    small = _gift_box("small_peppermint", 150, 170, 125, CREAM, CRIMSON, x=20, y=-145, rz=0, bow_h=28)
    stripe_l = s3d.at(
        s3d.material(s3d.box("small_peppermint_stripe_l", 14, 174, 120), *CRIMSON),
        x=20 - 42,
        y=-145,
        z=4,
    )
    stripe_r = s3d.at(
        s3d.material(s3d.box("small_peppermint_stripe_r", 14, 174, 120), *CRIMSON),
        x=20 + 42,
        y=-145,
        z=4,
    )

    return s3d.assembly("hol_gift_box_cluster_3", *large, *medium, *small, stripe_l, stripe_r)
