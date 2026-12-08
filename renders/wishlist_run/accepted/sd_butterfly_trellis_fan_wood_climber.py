"""Fan-shaped wooden spring garden trellis with clematis vines and butterflies."""
import sand3d as s3d

PINE = ("pine", "#EAE4DA")
LEAF = ("leaf", "#4E8434")
BUTTERFLY = ("painted_metal", "#FFE048")

WIDTH = 1100
DEPTH = 140
HEIGHT = 1850


def build():
    parts = []
    # Pine planter box base (1100 x 140 x 260 at z=0)
    planter = s3d.at(
        s3d.material(s3d.box("pine_planter_box", WIDTH, DEPTH, 260), *PINE),
        x=0,
        y=0,
        z=0,
    )
    parts.append(planter)

    # Five diverging vertical slats + horizontal crossbars up to z=1850
    slat_specs = [
        (-440, 1320, -14),
        (-220, 1560, -7),
        (0, 1850, 0),
        (220, 1560, 7),
        (440, 1320, 14),
    ]
    for idx, (sx, sh, ang) in enumerate(slat_specs):
        slat = s3d.at(
            s3d.material(s3d.box(f"trellis_slat_{idx}", 48, 36, sh), *PINE),
            x=sx,
            y=20,
            z=260,
            ry=ang,
        )
        parts.append(slat)

    for c_idx, cz in enumerate((620, 1020, 1420)):
        crossbar = s3d.at(
            s3d.material(s3d.box(f"trellis_crossbar_{c_idx}", 960, 28, 36), *PINE),
            x=0,
            y=20,
            z=cz,
        )
        parts.append(crossbar)

    # Leafy clematis vines climbing the slats
    with s3d.facets(6):
        for v_idx, (vx, vz) in enumerate(((-320, 420), (0, 680), (320, 420))):
            vine = s3d.at(
                s3d.material(s3d.cylinder(f"clematis_vine_{v_idx}", 24, 760), *LEAF),
                x=vx,
                y=-24,
                z=vz,
            )
            parts.append(vine)
            for b_idx in range(3):
                bud = s3d.at(
                    s3d.material(s3d.sphere(f"clematis_bud_{v_idx}_{b_idx}", 64), *LEAF),
                    x=vx + (-48 if b_idx % 2 == 0 else 48),
                    y=-24,
                    z=vz + 180 + b_idx * 220,
                )
                parts.append(bud)

    # Painted metal butterflies perched on crossbars
    for b_idx, (bx, bz) in enumerate(((-260, 656), (240, 1056), (0, 1456))):
        wing_l = s3d.at(
            s3d.material(s3d.box(f"butterfly_wing_l_{b_idx}", 56, 16, 48), *BUTTERFLY),
            x=bx - 28,
            y=-14,
            z=bz,
            ry=-25,
        )
        wing_r = s3d.at(
            s3d.material(s3d.box(f"butterfly_wing_r_{b_idx}", 56, 16, 48), *BUTTERFLY),
            x=bx + 28,
            y=-14,
            z=bz,
            ry=25,
        )
        parts.extend([wing_l, wing_r])

    return s3d.assembly("sd_butterfly_trellis_fan_wood_climber", *parts)
