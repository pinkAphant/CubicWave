"""smash_barrel_red_fuel: classic smashable red 200L explosive/fuel steel drum at z=0 (590x590x890mm).

Red painted steel drum body (d=572, facets(12)) with rolled top/bottom chime rims (d=590), two proud rolling ribs at z=300 and z=590, a white warning center band, a recessed top head (28mm deep) inside the open top chime ring, and twin brass bung plugs seated on the recessed head.
"""
import sand3d as s3d

RED = ("painted_metal", "#B3231B")
WHITE = ("painted_metal", "#E8E6DE")
BRASS = ("brass", "#C9A24A")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "smash_barrel_red_fuel",
    "mass_kg": {"smash_barrel_red_fuel": 24.0},
    "root_extras": {"propRole": "smashable_barrel", "socketType": "prop", "contactDots": []},
}


def build():
    with s3d.facets(12):
        body = s3d.cylinder("drum_body", 572, 878)
        s3d.at(body, z=6)
        recess = s3d.cylinder("head_recess_cutter", 480, 40)
        s3d.at(recess, z=856)
        body = s3d.material(s3d.cut(body, recess), *RED)

    with s3d.facets(8):
        chime_bot = s3d.material(s3d.cylinder("chime_bottom", 590, 24), *RED)
        s3d.at(chime_bot, z=0)
        chime_top = s3d.material(s3d.tube("chime_top", 590, 500, 24), *RED)
        s3d.at(chime_top, z=866)

    with s3d.facets(12):
        rib_low = s3d.material(s3d.cylinder("rolling_rib_low", 586, 18), *RED)
        s3d.at(rib_low, z=300)
        rib_high = s3d.material(s3d.cylinder("rolling_rib_high", 586, 18), *RED)
        s3d.at(rib_high, z=590)

        band = s3d.material(s3d.cylinder("warning_band", 578, 140), *WHITE)
        s3d.at(band, z=380)

    with s3d.facets(8):
        bung_l = s3d.material(s3d.cylinder("bung_plug_l", 60, 18), *BRASS)
        s3d.at(bung_l, x=-140, z=852)
        bung_r = s3d.material(s3d.cylinder("bung_plug_r", 60, 18), *BRASS)
        s3d.at(bung_r, x=140, z=852)

    return s3d.assembly(
        "smash_barrel_red_fuel",
        body, chime_bot, chime_top, rib_low, rib_high, band, bung_l, bung_r)
