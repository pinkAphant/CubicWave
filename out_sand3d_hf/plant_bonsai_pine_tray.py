"""Sculpted miniature Japanese-style pine Bonsai tree in glazed tray."""
import sand3d as s3d

TRAY = ("ceramic", "#2F4F66")
MOSS = ("moss", "#4F7842")
ROCK = ("rock", "#7A7D80")
BARK = ("bark", "#5C3F2B")
LEAF = ("leaf", "#2D6136")


def build():
    parts = []

    # 4 corner tray feet at z=0..16, tray body z=16..68
    for ix, fx in enumerate((-115, 115)):
        for iy, fy in enumerate((-75, 75)):
            foot = s3d.at(
                s3d.material(s3d.box(f"tray_foot_{ix}_{iy}", 32, 28, 18), *TRAY),
                x=fx,
                y=fy,
                z=0,
            )
            parts.append(foot)

    tray = s3d.at(
        s3d.material(s3d.box("ceramic_bonsai_tray", 280, 200, 52), *TRAY),
        x=0,
        y=0,
        z=16,
    )
    parts.append(tray)

    with s3d.facets(8):
        soil_mound = s3d.at(
            s3d.material(s3d.dome("mossy_soil_mound", 230, 36), *MOSS),
            x=0,
            y=0,
            z=62,
        )
        rock_a = s3d.at(
            s3d.material(s3d.sphere("decor_rock_a", 46), *ROCK),
            x=-68,
            y=-28,
            z=62,
        )
        rock_b = s3d.at(
            s3d.material(s3d.sphere("decor_rock_b", 34), *ROCK),
            x=58,
            y=34,
            z=62,
        )
        parts.extend([soil_mound, rock_a, rock_b])

        # S-curved gnarled bark trunk
        trunk = s3d.material(
            s3d.loft(
                "bonsai_trunk",
                s3d.at(s3d.circle(42), x=10, y=0, z=68),
                s3d.at(s3d.circle(36), x=-16, y=10, z=140),
                s3d.at(s3d.circle(28), x=22, y=-8, z=210),
                s3d.at(s3d.circle(22), x=0, y=0, z=270),
            ),
            *BARK,
        )
        # Three swept branches + flattened faceted pine-needle cloud pads
        branch_l = s3d.material(
            s3d.loft(
                "bonsai_branch_left",
                s3d.at(s3d.circle(22), x=-10, y=6, z=170),
                s3d.at(s3d.circle(16), x=-105, y=-20, z=235),
            ),
            *BARK,
        )
        branch_r = s3d.material(
            s3d.loft(
                "bonsai_branch_right",
                s3d.at(s3d.circle(20), x=16, y=-4, z=215),
                s3d.at(s3d.circle(14), x=112, y=24, z=280),
            ),
            *BARK,
        )
        pad_l = s3d.at(
            s3d.material(s3d.dome("needle_pad_left", 150, 60), *LEAF),
            x=-105,
            y=-45,
            z=225,
        )
        pad_r = s3d.at(
            s3d.material(s3d.dome("needle_pad_right", 136, 56), *LEAF),
            x=112,
            y=24,
            z=270,
        )
        pad_top = s3d.at(
            s3d.material(s3d.dome("needle_pad_crown", 170, 118), *LEAF),
            x=0,
            y=0,
            z=262,
        )
        # Small back pad to hit 260 mm depth cleanly
        branch_b = s3d.material(
            s3d.loft(
                "bonsai_branch_back",
                s3d.at(s3d.circle(18), x=0, y=0, z=220),
                s3d.at(s3d.circle(14), x=0, y=85, z=260),
            ),
            *BARK,
        )
        pad_b = s3d.at(
            s3d.material(s3d.dome("needle_pad_back", 110, 48), *LEAF),
            x=0,
            y=85,
            z=252,
        )
        parts.extend([trunk, branch_l, branch_r, branch_b, pad_l, pad_r, pad_top, pad_b])

    return s3d.assembly("plant_bonsai_pine_tray", *parts)
