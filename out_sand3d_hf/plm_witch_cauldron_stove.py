"""Cast-iron potbelly hearth stove with plum-glazed ceramic surround, glowing firebox, and bubbling cauldron."""
import sand3d as s3d

IRON = ("steel", "#26282D")
PLUM_TILE = ("ceramic", "#632250")
BRASS = ("brass", "#D2A34C")
EMBER = ("light", "#FF7733")
POTION = ("light", "#B652D9")

BASE_W = 540
BASE_D = 480
STOVE_D = 360
STOVE_H = 420


def build():
    parts = []
    # Stone/iron hearth base plate seated at z=0
    hearth = s3d.at(s3d.material(s3d.box("hearth_base_plate", BASE_W, BASE_D, 42), *IRON), z=0)
    parts.append(hearth)

    # Four cast-iron cabriole feet
    for i, (fx, fy) in enumerate([(-125, -110), (125, -110), (-125, 110), (125, 110)]):
        foot = s3d.at(s3d.material(s3d.box(f"stove_foot_{i}", 44, 44, 70), *IRON), x=fx, y=fy, z=42)
        parts.append(foot)

    body_z = 42 + 70  # 112
    with s3d.facets(12):
        # Potbelly stove drum with carved firebox opening on -Y front
        drum_raw = s3d.at(s3d.material(s3d.cylinder("stove_iron_drum", STOVE_D, STOVE_H), *IRON), z=body_z)
        firebox_cut = s3d.at(s3d.box("firebox_cavity_cut", 170, 220, 160), x=0, y=-110, z=body_z + 90)
        drum = s3d.material(s3d.cut(drum_raw, firebox_cut), *IRON)
        parts.append(drum)

        # Plum-glazed ceramic belly band around stove
        band_raw = s3d.cylinder("plum_tile_band", STOVE_D + 24, 150)
        band_hole = s3d.at(s3d.cylinder("band_inner_cut", STOVE_D - 8, 160), z=-5)
        band_front_cut = s3d.at(s3d.box("band_door_cut", 180, 140, 170), x=0, y=-STOVE_D // 2, z=-10)
        tile_band = s3d.at(s3d.material(s3d.cut(band_raw, band_hole, band_front_cut), *PLUM_TILE), z=body_z + 190)
        parts.append(tile_band)

        # Glowing ember core inside firebox
        embers = s3d.at(s3d.material(s3d.sphere("glowing_embers", 96), *EMBER), x=0, y=-40, z=body_z + 24)
        parts.append(embers)

        # Stovepipe chimney rising at rear +Y
        chimney = s3d.at(s3d.material(s3d.cylinder("stovepipe_chimney", 110, 620), *IRON), x=0, y=130, z=body_z + STOVE_H - 10)
        chimney_collar = s3d.at(s3d.material(s3d.cylinder("chimney_brass_collar", 136, 28), *BRASS), x=0, y=130, z=body_z + STOVE_H + 140)
        parts.extend([chimney, chimney_collar])

        # Hollowed cauldron seated on stove top ring + glowing plum potion + brass ladle
        top_z = body_z + STOVE_H
        cauldron_ring = s3d.at(s3d.material(s3d.cylinder("cauldron_burner_ring", 220, 20), *BRASS), x=0, y=-30, z=top_z)
        cauldron_profile = s3d.poly([
            (50, 0), (110, 40), (130, 120), (108, 180), (124, 195),
            (108, 195), (94, 176), (112, 120), (92, 46), (44, 18), (0, 18), (0, 0)
        ])
        cauldron = s3d.at(s3d.material(s3d.revolve("witch_cauldron", cauldron_profile, 360), *IRON), x=0, y=-30, z=top_z + 18)
        potion_pool = s3d.at(s3d.material(s3d.cylinder("plum_potion_pool", 184, 24), *POTION), x=0, y=-30, z=top_z + 150)
        ladle = s3d.at(s3d.material(s3d.box("brass_ladle_handle", 14, 14, 210), *BRASS), x=20, y=-30, z=top_z + 125, ry=28)
        parts.extend([cauldron_ring, cauldron, potion_pool, ladle])

    return s3d.assembly("plm_witch_cauldron_stove", *parts)
