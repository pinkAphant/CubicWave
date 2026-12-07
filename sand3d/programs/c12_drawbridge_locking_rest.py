"""Bascule seating rest with a live 200 mm prismatic locking bolt."""
import sand3d as s3d
from c12_bridge_common import CONCRETE, DARK_STEEL, STEEL

PIECE_META = {
    "mass_kg": {"drawbridge_lock_bolt": 12.0},
    "roles": {"drawbridge_lock_bolt": "drawbridge_lock"},
    "node_extras": {"drawbridge_lock_bolt": {"unlockedTargetM": 0.0, "lockedTargetM": 0.2}},
}


def build():
    base = s3d.material(s3d.box("locking_rest_base", 750, 1000, 600), *CONCRETE)
    cheek_l = s3d.material(s3d.at(s3d.box("locking_cheek_left", 120, 800, 400), x=-315, z=600), *DARK_STEEL)
    cheek_r = s3d.material(s3d.at(s3d.box("locking_cheek_right", 120, 800, 400), x=315, z=600), *STEEL)
    seat = s3d.material(s3d.at(s3d.box("locking_seat", 500, 800, 80), z=600), *STEEL)
    bolt = s3d.material(s3d.at(s3d.box("locking_bolt_body", 500, 200, 200), x=0, z=720), *STEEL)
    s3d.joint("drawbridge_lock_bolt", bolt, on=s3d.bbox(cheek_l, "+X"), kind="prismatic", axis="X", range=(0, 200))
    return s3d.assembly("c12_drawbridge_locking_rest", base, cheek_l, cheek_r, seat, bolt)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_drawbridge_locking_rest.glb")
