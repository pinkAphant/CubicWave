"""smash_barrel_toxic_yellow: smashable yellow hazard toxic waste steel drum at z=0 (590x590x890mm).

Hazard-yellow painted steel drum (d=572, facets(12)) with rolled chimes, twin rolling ribs, a bold dark central hazard band, a bolted steel clamp head seated in the recessed top (inside the open chime ring), and a bright-green glossy toxic puddle lip around the steel bung cap with a drip down the shell.
"""
import sand3d as s3d

YELLOW = ("painted_metal", "#E3B616")
DARK = ("painted_metal", "#26262A")
STEEL = ("steel", "#7A7F85")
TOXIC = ("glossy_plastic", "#39D353")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "smash_barrel_toxic_yellow",
    "mass_kg": {"smash_barrel_toxic_yellow": 32.0},
    "root_extras": {"propRole": "smashable_barrel", "socketType": "prop", "contactDots": []},
}


def build():
    with s3d.facets(12):
        body = s3d.cylinder("drum_body", 572, 878)
        s3d.at(body, z=6)
        recess = s3d.cylinder("head_recess_cutter", 480, 40)
        s3d.at(recess, z=856)
        body = s3d.material(s3d.cut(body, recess), *YELLOW)

    with s3d.facets(8):
        chime_bot = s3d.material(s3d.cylinder("chime_bottom", 590, 24), *YELLOW)
        s3d.at(chime_bot, z=0)
        chime_top = s3d.material(s3d.tube("chime_top", 590, 500, 24), *YELLOW)
        s3d.at(chime_top, z=866)

        head = s3d.material(s3d.cylinder("clamp_head", 478, 12), *STEEL)
        s3d.at(head, z=854)

    with s3d.facets(12):
        rib_low = s3d.material(s3d.cylinder("rolling_rib_low", 586, 18), *YELLOW)
        s3d.at(rib_low, z=300)
        rib_high = s3d.material(s3d.cylinder("rolling_rib_high", 586, 18), *YELLOW)
        s3d.at(rib_high, z=590)

        band = s3d.material(s3d.cylinder("hazard_band", 578, 160), *DARK)
        s3d.at(band, z=370)

    with s3d.facets(8):
        puddle = s3d.material(s3d.cylinder("toxic_puddle", 110, 10), *TOXIC)
        s3d.at(puddle, x=60, z=860)

        bung = s3d.material(s3d.cylinder("bung_cap", 60, 20), *STEEL)
        s3d.at(bung, x=60, z=862)

    drip = s3d.material(s3d.box("toxic_drip", 30, 12, 70), *TOXIC)
    s3d.at(drip, x=60, y=272, z=790)

    return s3d.assembly(
        "smash_barrel_toxic_yellow",
        body, chime_bot, chime_top, head, rib_low, rib_high, band, puddle, bung, drip)
