"""Colorful ripstop diamond kite with ribbon tail and wooden winder spool."""
import sand3d as s3d

OAK = ("oak", "#B58352")
RED = ("fabric", "#FF595E")
YELLOW = ("fabric", "#FFCA3A")
PINE = ("pine", "#C6935A")
TEAL = ("fabric", "#38B6FF")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "kite_sail",
    "mass_kg": {"kite_sail": 0.45},
    "root_extras": {"propRole": "hobby_kite", "socketType": "prop", "contactDots": []},
}


def build():
    parts = []
    # Wooden winder spool seated at z=0
    with s3d.facets(8):
        spool_base = s3d.at(s3d.material(s3d.cylinder("winder_spool_base", 110, 18), *PINE), x=-160, z=0)
        spool_core = s3d.at(s3d.material(s3d.cylinder("winder_spool_core", 56, 90), *PINE), x=-160, z=18)
        spool_top = s3d.at(s3d.material(s3d.cylinder("winder_spool_top", 110, 18), *PINE), x=-160, z=108)
        parts.extend([spool_base, spool_core, spool_top])

    # Oak cross-spars (vertical spine + horizontal bow)
    spine = s3d.at(s3d.material(s3d.box("kite_spine", 16, 16, 520), *OAK), x=40, z=160)
    bow = s3d.at(s3d.material(s3d.box("kite_bow", 420, 16, 16), *OAK), x=40, z=420)
    parts.extend([spine, bow])

    # Diamond sail split into red top and yellow bottom halves
    sail_top = s3d.at(s3d.material(s3d.box("kite_sail", 380, 10, 180), *RED), x=40, z=428)
    sail_bot = s3d.at(s3d.material(s3d.box("kite_sail_bottom", 260, 10, 180), *YELLOW), x=40, z=248)
    parts.extend([sail_top, sail_bot])

    # Ribbon tail segments
    for i in range(4):
        rib = s3d.at(
            s3d.material(s3d.box(f"tail_ribbon_{i}", 34, 10, 48), *(RED if i % 2 == 0 else TEAL)),
            x=40 + (i % 2) * 16,
            z=200 - i * 48,
        )
        parts.append(rib)

    return s3d.assembly("hobby_kite_diamond_spool_stand", *parts)
