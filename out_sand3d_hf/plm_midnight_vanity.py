"""Art-deco plum-lacquered dressing vanity with arched cheval mirror, brass pulls, and velvet stool."""
import sand3d as s3d

PLUM = ("glossy_plastic", "#59204A")
WALNUT = ("walnut", "#462A22")
BRASS = ("brass", "#D5A950")
MIRROR = ("chrome", "#D9E4EC")
VELVET = ("velvet", "#742D61")

TABLE_W = 1040
TABLE_D = 460
LEG_H = 580
BODY_H = 160


def build():
    parts = []
    # Plush plum-velvet area rug connecting vanity and stool at z=0
    rug = s3d.at(s3d.material(s3d.box("vanity_area_rug", 1200, 1080, 12), *VELVET), x=0, y=-180, z=0)
    parts.append(rug)

    # Four fluted walnut legs with brass feet seated on rug (z=12)
    with s3d.facets(10):
        for i, (lx, ly) in enumerate([
            (-TABLE_W // 2 + 54, -TABLE_D // 2 + 54),
            (TABLE_W // 2 - 54, -TABLE_D // 2 + 54),
            (-TABLE_W // 2 + 54, TABLE_D // 2 - 54),
            (TABLE_W // 2 - 54, TABLE_D // 2 - 54),
        ]):
            foot = s3d.at(s3d.material(s3d.cylinder(f"vanity_foot_{i}", 38, 44), *BRASS), x=lx, y=ly, z=12)
            leg = s3d.at(s3d.material(s3d.cylinder(f"vanity_leg_{i}", 48, LEG_H - 56), *WALNUT), x=lx, y=ly, z=56)
            parts.extend([foot, leg])

    # Plum-lacquered tabletop apron with twin drawer fronts and brass pulls
    apron = s3d.at(s3d.material(s3d.box("vanity_apron", TABLE_W, TABLE_D, BODY_H), *PLUM), z=LEG_H)
    table_top = s3d.at(s3d.material(s3d.box("vanity_walnut_top", TABLE_W + 24, TABLE_D + 24, 24), *WALNUT), z=LEG_H + BODY_H)
    parts.extend([apron, table_top])

    top_z = LEG_H + BODY_H + 24  # 764
    for idx, dx in enumerate([-260, 260]):
        drawer_face = s3d.at(s3d.material(s3d.box(f"drawer_face_{idx}", 380, 18, 110), *WALNUT), x=dx, y=-TABLE_D // 2 - 9, z=LEG_H + 25)
        with s3d.facets(10):
            pull = s3d.at(s3d.at(s3d.material(s3d.cylinder(f"brass_pull_{idx}", 26, 20), *BRASS), rx=90), x=dx, y=-TABLE_D // 2 - 14, z=LEG_H + 67)
        parts.extend([drawer_face, pull])

    # Arched cheval mirror frame & mirror pane mounted at rear +Y
    frame_w = 560
    frame_h = 620
    frame_raw = s3d.box("mirror_frame_outer", frame_w, 34, frame_h)
    frame_hole = s3d.at(s3d.box("mirror_frame_cut", frame_w - 64, 40, frame_h - 64), z=32)
    mirror_frame = s3d.at(s3d.material(s3d.cut(frame_raw, frame_hole), *WALNUT), x=0, y=TABLE_D // 2 - 44, z=top_z)
    mirror_pane = s3d.at(s3d.material(s3d.box("vanity_mirror_pane", frame_w - 64, 8, frame_h - 64), *MIRROR), x=0, y=TABLE_D // 2 - 44, z=top_z + 32)
    parts.extend([mirror_frame, mirror_pane])

    # Matching velvet vanity stool seated on rug (z=12)
    stool_x, stool_y = 0, -TABLE_D // 2 - 260
    with s3d.facets(12):
        stool_base = s3d.at(s3d.material(s3d.cylinder("stool_brass_base", 280, 24), *BRASS), x=stool_x, y=stool_y, z=12)
        stool_stem = s3d.at(s3d.material(s3d.cylinder("stool_walnut_stem", 64, 328), *WALNUT), x=stool_x, y=stool_y, z=36)
        stool_cushion = s3d.at(s3d.material(s3d.cylinder("stool_velvet_cushion", 340, 110), *VELVET), x=stool_x, y=stool_y, z=364)
        parts.extend([stool_base, stool_stem, stool_cushion])

    return s3d.assembly("plm_midnight_vanity", *parts)
