"""Faceted plum-velvet and brass sugarplum music box with a revolute hinged lid and spinning stage."""
import sand3d as s3d

PLUM = ("velvet", "#5D204D")
WALNUT = ("walnut", "#4E2E23")
BRASS = ("brass", "#D6AA50")
GOLD_LIGHT = ("light", "#FFD27A")

BOX_W = 240
BOX_D = 180
BOX_H = 110
WALL_T = 16


def build():
    parts = []
    # Four brass ball feet seated at z=0
    with s3d.facets(10):
        for i, (fx, fy) in enumerate([
            (-BOX_W // 2 + 24, -BOX_D // 2 + 24),
            (BOX_W // 2 - 24, -BOX_D // 2 + 24),
            (-BOX_W // 2 + 24, BOX_D // 2 - 24),
            (BOX_W // 2 - 24, BOX_D // 2 - 24),
        ]):
            foot = s3d.at(s3d.material(s3d.sphere(f"brass_foot_{i}", 24), *BRASS), x=fx, y=fy, z=0)
            parts.append(foot)

    # Hollowed plum-velvet & walnut music box body
    body_z = 22
    body_raw = s3d.box("music_box_body", BOX_W, BOX_D, BOX_H)
    body_hollow = s3d.material(s3d.shell(body_raw, WALL_T, open="+Z"), *WALNUT)
    body_placed = s3d.at(body_hollow, z=body_z)
    parts.append(body_placed)

    # Plum velvet outer wrap band
    band_raw = s3d.box("velvet_wrap_band", BOX_W + 12, BOX_D + 12, BOX_H - 28)
    band_cut = s3d.at(s3d.box("velvet_wrap_cut", BOX_W - 8, BOX_D - 8, BOX_H - 20), z=-4)
    velvet_band = s3d.at(s3d.material(s3d.cut(band_raw, band_cut), *PLUM), z=body_z + 14)
    parts.append(velvet_band)

    # Interior spinning brass stage + sugarplum crystal finial
    with s3d.facets(10):
        stage = s3d.at(s3d.material(s3d.cylinder("brass_stage", 100, 16), *BRASS), z=body_z + WALL_T)
        pedestal = s3d.at(s3d.material(s3d.cylinder("finial_stem", 18, 36), *BRASS), z=body_z + WALL_T + 16)
        sugarplum = s3d.at(s3d.material(s3d.sphere("sugarplum_gem", 38), *GOLD_LIGHT), z=body_z + WALL_T + 52)
        parts.extend([stage, pedestal, sugarplum])

        # Side winding key
        key_shaft = s3d.at(s3d.at(s3d.material(s3d.cylinder("wind_key_shaft", 14, 34), *BRASS), ry=90), x=BOX_W // 2, y=0, z=body_z + BOX_H // 2 - 7)
        key_bow = s3d.at(s3d.at(s3d.material(s3d.torus("wind_key_bow", 38, 10), *BRASS), ry=90), x=BOX_W // 2 + 28, y=0, z=body_z + BOX_H // 2 - 19)
        parts.extend([key_shaft, key_bow])

    # Articulated hinged lid on +Y back edge (revolute around X)
    lid_z = body_z + BOX_H
    lid_base = s3d.at(s3d.material(s3d.box("lid_walnut_panel", BOX_W + 12, BOX_D + 12, 22), *WALNUT), z=lid_z)
    lid_crown = s3d.at(s3d.material(s3d.box("lid_velvet_crown", BOX_W - 28, BOX_D - 28, 16), *PLUM), z=lid_z + 22)
    with s3d.facets(8):
        medallion = s3d.at(s3d.material(s3d.cylinder("lid_brass_medallion", 64, 10), *BRASS), z=lid_z + 38)
    lid_grp = s3d.group("music_box_lid", lid_base, lid_crown, medallion)
    parts.append(s3d.joint("lid_hinge", lid_grp, on=s3d.bbox(body_placed, "+Y+Z"), kind="revolute", axis="X", range=(-95, 0)))

    return s3d.assembly("plm_sugarplum_music_box", *parts)
