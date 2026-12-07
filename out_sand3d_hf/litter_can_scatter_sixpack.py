"""litter_can_scatter_sixpack — 420x360x126 mm curb scatter of six beverage cans.

3 upright, 1 rolling on its side, 2 stomped flat; faceted red/teal/gold painted_metal
bodies with bare aluminium rims, every can touching its neighbour and the ground at z=0.
Dynamic physics prop (0.8 kg). Materials: painted_metal, aluminium.
"""
import sand3d as s3d

ALU = ("aluminium", "#c9ced2")
RED = ("painted_metal", "#b8242a")
TEAL = ("painted_metal", "#1f8a84")
GOLD = ("painted_metal", "#d8a832")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "can_up_0_body",
    "mass_kg": {"can_up_0_body": 0.8},
    "root_extras": {"propRole": "litter_can_scatter", "socketType": "prop", "contactDots": []},
}


def _upright(prefix, x, y, color):
    body = s3d.cylinder(f"{prefix}_body", 66, 116)
    rim = s3d.cylinder(f"{prefix}_rim", 60, 10)
    return [s3d.material(s3d.at(body, x=x, y=y, z=0), *color),
            s3d.material(s3d.at(rim, x=x, y=y, z=116), *ALU)]


def _flat(prefix, x, y, color, rx):
    body = s3d.cylinder(f"{prefix}_body", 110, 24)
    rim = s3d.cylinder(f"{prefix}_rim", 100, 10)
    return [s3d.material(s3d.at(body, x=x, y=y, z=8, rx=rx), *color),
            s3d.material(s3d.at(rim, x=x, y=y, z=32, rx=rx), *ALU)]


def build():
    parts = []
    with s3d.facets(8):
        # tall roll can on its side, tilted slightly, bridging the cluster
        roll = s3d.cylinder("can_roll_body", 66, 170)
        parts.append(s3d.material(s3d.at(roll, x=-85, y=-15, z=33, ry=90, rz=10), *GOLD))
        roll_rim = s3d.cylinder("can_roll_rim", 60, 10)
        parts.append(s3d.material(s3d.at(roll_rim, x=82, y=15, z=33, ry=90, rz=10), *ALU))
        # chain: flat_0 -> up_0 -> roll (left end), roll rim -> up_1 -> flat_1
        parts += _upright("can_up_0", -94, -74, RED)
        parts += _flat("can_flat_0", -149, -127, TEAL, 8)
        parts += _upright("can_up_1", 114, 56, TEAL)
        parts += _flat("can_flat_1", 160, 118, GOLD, -8)
        # third upright leaning against the roll can's flank
        parts += _upright("can_up_2", 0, 62, RED)
    return s3d.assembly("litter_can_scatter_sixpack", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/litter_can_scatter_sixpack.glb")
