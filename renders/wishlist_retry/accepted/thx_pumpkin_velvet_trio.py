"""Jewel-tone plush velvet pumpkin trio with curled oak stems."""
import sand3d as s3d

VELVET_ORANGE = ("velvet", "#ea580c")
VELVET_TEAL = ("velvet", "#0f766e")
VELVET_AMBER = ("velvet", "#f59e0b")
OAK = ("oak", "#5c3a21")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "pumpkin_orange",
    "mass_kg": {"pumpkin_orange": 1.2},
    "root_extras": {"propRole": "pumpkin_trio", "socketType": "tabletop", "contactDots": []},
}


def build():
    parts = []
    with s3d.facets(8):
        # Orange pumpkin (left, 100 mm dia)
        p_orange = s3d.at(
            s3d.material(s3d.sphere("pumpkin_orange", 100), *VELVET_ORANGE),
            x=-90,
            y=0,
            z=0,
        )
        stem_orange = s3d.at(
            s3d.material(s3d.cylinder("stem_orange", 16, 36), *OAK),
            x=-90,
            y=0,
            z=96,
        )
        parts.extend([p_orange, stem_orange])

        # Teal pumpkin (center, 120 mm dia)
        p_teal = s3d.at(
            s3d.material(s3d.sphere("pumpkin_teal", 120), *VELVET_TEAL),
            x=0,
            y=0,
            z=0,
        )
        stem_teal = s3d.at(
            s3d.material(s3d.cylinder("stem_teal", 18, 45), *OAK),
            x=0,
            y=0,
            z=112,
        )
        parts.extend([p_teal, stem_teal])

        # Amber pumpkin (right, 90 mm dia)
        p_amber = s3d.at(
            s3d.material(s3d.sphere("pumpkin_amber", 90), *VELVET_AMBER),
            x=95,
            y=0,
            z=0,
        )
        stem_amber = s3d.at(
            s3d.material(s3d.cylinder("stem_amber", 14, 32), *OAK),
            x=95,
            y=0,
            z=84,
        )
        parts.extend([p_amber, stem_amber])

    return s3d.assembly("thx_pumpkin_velvet_trio", *parts)
