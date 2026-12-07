"""C12 3000x740x3000 mm 5-facet residential bow window wall."""
import math
import sand3d as s3d

SAGE = ("pine", "#95A193")
BIRCH = ("birch", "#F3F0E8")
METAL = ("painted_metal", "#373E45")
GLASS = ("glass", "#9ED0EC")


def _bow_poly(depth_proj, half_w):
    pts = [(-half_w, -106)]
    for deg in (-60, -30, 0, 30, 60):
        rad = math.radians(deg)
        px = round(half_w * math.sin(rad))
        py = -106 - round(depth_proj * math.cos(rad))
        pts.append((px, py))
    pts.append((half_w, -106))
    return s3d.poly(pts)


def build():
    parts = []

    # Host wall piers, spandrel, lintel
    pier_l = s3d.at(
        s3d.material(s3d.box("wall_pier_left", 300, 220, 3000), *SAGE),
        x=-1350,
        y=0,
        z=0,
    )
    pier_r = s3d.at(
        s3d.material(s3d.box("wall_pier_right", 300, 220, 3000), *SAGE),
        x=1350,
        y=0,
        z=0,
    )
    wall_bot = s3d.at(
        s3d.material(s3d.box("wall_lower_spandrel", 2400, 212, 850), *SAGE),
        x=0,
        y=0,
        z=0,
    )
    wall_top = s3d.at(
        s3d.material(s3d.box("wall_upper_lintel", 2400, 212, 650), *SAGE),
        x=0,
        y=0,
        z=2350,
    )
    parts.extend([pier_l, pier_r, wall_bot, wall_top])

    # Curved knee skirt + sill + awning cap
    skirt = s3d.at(
        s3d.material(s3d.extrude("bow_knee_skirt", _bow_poly(510, 1200), 850), *SAGE),
        z=0,
    )
    sill = s3d.at(
        s3d.material(s3d.extrude("bow_sill_ledge", _bow_poly(524, 1220), 40), *BIRCH),
        z=850,
    )
    cap_bot = s3d.at(_bow_poly(524, 1220), z=2350)
    cap_top = s3d.at(_bow_poly(60, 1100), z=2660)
    awning_cap = s3d.material(
        s3d.loft("bow_awning_cap", cap_bot, cap_top), *METAL
    )
    parts.extend([skirt, sill, awning_cap])

    # 3 center fixed lites (angles -15, 0, +15)
    for idx, (cx, cy, ang) in enumerate(((-470, -540, 18), (0, -600, 0), (470, -540, -18))):
        mullion = s3d.at(
            s3d.material(s3d.box(f"bow_mullion_{idx}", 56, 68, 1460), *BIRCH),
            x=cx - 220 if idx == 0 else (cx + 220 if idx == 2 else cx - 220),
            y=cy + 40,
            z=890,
            rz=ang,
        )
        pane = s3d.at(
            s3d.material(s3d.box(f"bow_fixed_glass_{idx}", 500, 16, 1420 if idx == 1 else 1468), *GLASS),
            x=cx,
            y=cy,
            z=910 if idx == 1 else 886,
            rz=ang,
        )
        parts.extend([mullion, pane])

    # Outer left/right hinged casement sashes
    for side, cx, cy, ang, jname, jrange in (
        ("l", -930, -340, 42, "bow_casement_l_hinge", (-85, 0)),
        ("r", 930, -340, -42, "bow_casement_r_hinge", (0, 85)),
    ):
        top_rail = s3d.at(
            s3d.material(s3d.box(f"bow_sash_top_{side}", 480, 44, 48), *BIRCH),
            x=cx,
            y=cy,
            z=2300,
            rz=ang,
        )
        bot_rail = s3d.at(
            s3d.material(s3d.box(f"bow_sash_bot_{side}", 480, 44, 48), *BIRCH),
            x=cx,
            y=cy,
            z=890,
            rz=ang,
        )
        glass = s3d.at(
            s3d.material(s3d.box(f"bow_sash_glass_{side}", 440, 14, 1362), *GLASS),
            x=cx,
            y=cy,
            z=938,
            rz=ang,
        )
        sash_group = s3d.group(f"bow_casement_group_{side}", top_rail, bot_rail, glass)
        sash_joint = s3d.joint(
            jname,
            sash_group,
            on=s3d.bbox(pier_l if side == "l" else pier_r, "+X-Y" if side == "l" else "-X-Y"),
            kind="revolute",
            axis="Z",
            range=jrange,
        )
        parts.append(sash_joint)

    return s3d.assembly("c12_win_bow_five_lite_3x3", *parts)
