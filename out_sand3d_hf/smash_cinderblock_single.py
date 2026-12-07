"""smash_cinderblock_single: single hollow two-core grey concrete cinderblock at z=0 (400x200x200mm).

Chamfered 400x200x200 concrete block with two cleanly through-cut vertical rectangular core voids (130x120 at x=+-95) leaving honest 40mm outer shells and a 60mm central web.
"""
import sand3d as s3d

CONCRETE = ("concrete", "#8E8E88")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "smash_cinderblock_single",
    "mass_kg": {"smash_cinderblock_single": 16.0},
    "root_extras": {"propRole": "smashable_block", "socketType": "prop", "contactDots": []},
}


def build():
    block = s3d.chamfer(s3d.box("cinderblock_body", 400, 200, 200), 8)
    for side, cx in (("l", -95), ("r", 95)):
        core = s3d.box(f"core_cutter_{side}", 130, 120, 240)
        s3d.at(core, x=cx, z=-20)
        block = s3d.cut(block, core)
    block = s3d.material(block, *CONCRETE)
    s3d.at(block, z=0)
    return s3d.assembly("smash_cinderblock_single", block)
