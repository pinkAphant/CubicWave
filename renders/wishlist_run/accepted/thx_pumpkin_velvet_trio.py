"""Jewel-tone plush velvet pumpkin trio with curled oak stems."""
import sand3d as s3d

ORANGE = ("velvet", "#ea580c")
TEAL = ("velvet", "#0f766e")
AMBER = ("velvet", "#f59e0b")
OAK = ("oak", "#5c3a21")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "pumpkin_0",
    "mass_kg": {"pumpkin_0": 0.8, "pumpkin_1": 0.8, "pumpkin_2": 0.8},
    "root_extras": {"propRole": "pumpkin_trio", "socketType": "tabletop", "contactDots": []},
}


def build():
    parts = []
    with s3d.facets(8):
        for i, (mat, x, y, d) in enumerate(((ORANGE, -80, 0, 150), (TEAL, 80, 0, 150), (AMBER, 0, 60, 120))):
            r = d // 2
            h = int(d * 0.8)
            pumpkin = s3d.at(s3d.material(s3d.sphere(f"pumpkin_{i}", d), *mat), x=x, y=y, z=0)
            parts.append(pumpkin)
            stem = s3d.at(s3d.material(s3d.cylinder(f"stem_{i}", 20, 30), *OAK), x=x, y=y, z=h - 10)
            parts.append(stem)
    return s3d.assembly("thx_pumpkin_velvet_trio", *parts)
