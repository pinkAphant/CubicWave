"""3-panel mobile hospital privacy curtain screen seated at z=0."""
import sand3d as s3d

CHROME = ("chrome", "#D0D8DE")
RUBBER = ("rubber", "#24262A")
CURTAIN = ("fabric", "#A6CCE0")


def _panel_parts(prefix, x_center, w, z_bot, h):
    post_l = s3d.at(
        s3d.material(s3d.box(f"{prefix}_post_l", 26, 26, h), *CHROME),
        x=x_center - w // 2 + 13,
        z=z_bot,
    )
    post_r = s3d.at(
        s3d.material(s3d.box(f"{prefix}_post_r", 26, 26, h), *CHROME),
        x=x_center + w // 2 - 13,
        z=z_bot,
    )
    rail_top = s3d.at(
        s3d.material(s3d.box(f"{prefix}_rail_top", w - 52, 24, 24), *CHROME),
        x=x_center,
        z=z_bot + h - 24,
    )
    rail_bot = s3d.at(
        s3d.material(s3d.box(f"{prefix}_rail_bot", w - 52, 24, 24), *CHROME),
        x=x_center,
        z=z_bot + 120,
    )
    fabric = s3d.at(
        s3d.material(s3d.box(f"{prefix}_curtain", w - 52, 14, h - 168), *CURTAIN),
        x=x_center,
        z=z_bot + 144,
    )
    return post_l, post_r, rail_top, rail_bot, fabric


def build():
    parts = []
    # Center wheeled caster T-feet (420 mm deep)
    for sx in (-1, 1):
        foot = s3d.at(
            s3d.material(s3d.box(f"center_t_foot_{sx}", 28, 420, 26), *CHROME),
            x=sx * 287,
            z=32,
        )
        parts.append(foot)
        with s3d.facets(8):
            for sy in (-1, 1):
                caster = s3d.at(
                    s3d.material(s3d.cylinder(f"caster_{sx}_{sy}", 36, 20), *RUBBER),
                    x=sx * 287 - 10,
                    y=sy * 175,
                    z=18,
                    ry=90,
                )
                parts.append(caster)

    # Center stationary frame
    c_pl, c_pr, c_rt, c_rb, c_fab = _panel_parts("center", 0, 600, 58, 1722)
    parts.extend([c_pl, c_pr, c_rt, c_rb, c_fab])

    # Left wing panel (x=-930..-300) hinged on center_post_l
    l_parts = _panel_parts("wing_l", -615, 630, 110, 1670)
    wing_l = s3d.group("wing_left_group", *l_parts)
    hinge_l = s3d.joint(
        "panel_fold_l",
        wing_l,
        on=s3d.bbox(c_pl, "-X-Z"),
        kind="revolute",
        axis="Z",
        range=(-135, 135),
    )

    # Right wing panel (x=+300..+930) hinged on center_post_r
    r_parts = _panel_parts("wing_r", 615, 630, 110, 1670)
    wing_r = s3d.group("wing_right_group", *r_parts)
    hinge_r = s3d.joint(
        "panel_fold_r",
        wing_r,
        on=s3d.bbox(c_pr, "+X-Z"),
        kind="revolute",
        axis="-Z",
        range=(-135, 135),
    )

    return s3d.assembly("clinic_privacy_screen", *parts, hinge_l, hinge_r)
