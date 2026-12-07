"""C12 3000x860x3000 mm 3-facet canted bay window wall."""
import sand3d as s3d

SAGE = ("pine", "#95A193")
COPPER = ("copper", "#9F6340")
OAK = ("oak", "#BE8F58")
BIRCH = ("birch", "#F3F0E8")
GLASS = ("glass", "#9ED0EC")


def _bay_poly(y_front, y_back, half_w_outer, half_w_inner):
    return s3d.poly([
        (-half_w_outer, y_back),
        (-half_w_inner, y_front),
        (half_w_inner, y_front),
        (half_w_outer, y_back),
    ])


def build():
    parts = []

    # Host wall piers, lower wall, upper lintel (220 mm thick, y=-110..+110)
    pier_l = s3d.at(
        s3d.material(s3d.box("wall_pier_left", 420, 220, 3000), *SAGE),
        x=-1290,
        y=0,
        z=0,
    )
    pier_r = s3d.at(
        s3d.material(s3d.box("wall_pier_right", 420, 220, 3000), *SAGE),
        x=1290,
        y=0,
        z=0,
    )
    wall_bot = s3d.at(
        s3d.material(s3d.box("wall_lower_spandrel", 2160, 212, 850), *SAGE),
        x=0,
        y=0,
        z=0,
    )
    wall_top = s3d.at(
        s3d.material(s3d.box("wall_upper_lintel", 2160, 212, 650), *SAGE),
        x=0,
        y=0,
        z=2350,
    )
    parts.extend([pier_l, pier_r, wall_bot, wall_top])

    # Projecting canted bay skirt (z=0..850) & corbel brackets
    skirt = s3d.at(
        s3d.material(s3d.extrude("bay_lower_skirt", _bay_poly(-740, -106, 1080, 620), 850), *SAGE),
        z=0,
    )
    seat_bench = s3d.at(
        s3d.material(s3d.extrude("oak_window_seat", _bay_poly(-690, 90, 1060, 600), 50), *OAK),
        z=480,
    )
    sill_ledge = s3d.at(
        s3d.material(s3d.extrude("bay_sill_ledge", _bay_poly(-750, -90, 1100, 630), 40), *BIRCH),
        z=850,
    )
    parts.extend([skirt, seat_bench, sill_ledge])

    for sx in (-620, 620):
        corbel = s3d.at(
            s3d.material(s3d.box(f"corbel_bracket_{sx}", 60, 140, 140), *BIRCH),
            x=sx,
            y=-680,
            z=706,
        )
        parts.append(corbel)

    # Copper standing-seam mini hip roof cap above z=2346
    roof_base = s3d.at(_bay_poly(-750, -90, 1100, 630), z=2346)
    roof_peak = s3d.at(s3d.rect(1220, 100), x=0, y=-150, z=2720)
    copper_roof = s3d.material(
        s3d.loft("copper_bay_roof", roof_base, roof_peak), *COPPER
    )
    parts.append(copper_roof)

    # Center fixed picture frame & glass (1200 x 1450)
    center_frame_t = s3d.at(
        s3d.material(s3d.box("center_frame_top", 1260, 70, 50), *BIRCH),
        x=0,
        y=-715,
        z=2300,
    )
    center_post_l = s3d.at(
        s3d.material(s3d.box("center_mullion_l", 60, 70, 1410), *BIRCH),
        x=-600,
        y=-715,
        z=890,
    )
    center_post_r = s3d.at(
        s3d.material(s3d.box("center_mullion_r", 60, 70, 1410), *BIRCH),
        x=600,
        y=-715,
        z=890,
    )
    center_glass = s3d.at(
        s3d.material(s3d.box("center_picture_glass", 1140, 16, 1410), *GLASS),
        x=0,
        y=-715,
        z=890,
    )
    parts.extend([center_frame_t, center_post_l, center_post_r, center_glass])

    # Flanking outward-swinging hinged casement sashes on 30-deg canted cheeks
    for side, sx, cx, ang, jname, jrange in (
        ("l", -1, -840, 54, "bay_casement_l_hinge", (-90, 0)),
        ("r", 1, 840, -54, "bay_casement_r_hinge", (0, 90)),
    ):
        sash_top = s3d.at(
            s3d.material(s3d.box(f"casement_top_{side}", 720, 44, 48), *BIRCH),
            x=cx,
            y=-412,
            z=2248,
            rz=ang,
        )
        sash_bot = s3d.at(
            s3d.material(s3d.box(f"casement_bot_{side}", 720, 44, 48), *BIRCH),
            x=cx,
            y=-412,
            z=894,
            rz=ang,
        )
        sash_glass = s3d.at(
            s3d.material(s3d.box(f"casement_glass_{side}", 660, 14, 1314), *GLASS),
            x=cx,
            y=-412,
            z=938,
            rz=ang,
        )
        sash_group = s3d.group(f"casement_group_{side}", sash_top, sash_bot, sash_glass)
        anchor_ob = center_post_l if sx == -1 else center_post_r
        sash_joint = s3d.joint(
            jname,
            sash_group,
            on=s3d.bbox(anchor_ob, "-X-Y" if sx == -1 else "+X-Y"),
            kind="revolute",
            axis="Z",
            range=jrange,
        )
        parts.append(sash_joint)

    return s3d.assembly("c12_win_bay_canted_3x3", *parts)
