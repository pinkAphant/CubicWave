"""C12 6000x220x1500 mm symmetric full-width rambler gable-end triangle wall seated at z=0 (6:12 pitch peaking at x=0, z=1500 mm): horizontal sage `pine` (#95a193) siding strips, white `birch` (#f2efe8) verge trim boards, and a centered 540 mm octagonal `aluminium` (#dce0e4) louvered attic vent framed in `birch`.

Envelope: `(-3000, +3000)` x `(-220, +220)` x `(0, 1500)` mm.
"""
import math

import sand3d as s3d

W, D, H = 6000, 220, 1500
SAGE, BIRCH, ALUM = ("pine", "#95a193"), ("birch", "#f2efe8"), ("aluminium", "#dce0e4")

PIECE_META = {
    "colliderMode": "trimesh",
    "no_collider": ["siding_strip_011", "ridge_trim", "ridge_trim.002", "vent_panel_00"],
    "roles": {
        "siding_strip_000": "wall_panel",
        "siding_strip_001": "wall_panel",
        "siding_strip_002": "wall_panel",
        "siding_strip_003": "wall_panel",
        "siding_strip_004": "wall_panel",
        "siding_strip_005": "wall_panel",
        "siding_strip_006": "wall_panel",
        "siding_strip_007": "wall_panel",
        "siding_strip_008": "wall_panel",
        "siding_strip_009": "wall_panel",
        "siding_strip_010": "wall_panel",
        "siding_strip_011": "wall_panel",
        "ridge_trim": "wall_trim",
        "ridge_trim.002": "wall_trim",
        "verge_trim": "wall_trim",
        "verge_trim.002": "wall_trim",
        "attic_frame": "wall_trim",
        "vent": "vent",
        "vent_panel_00": "vent_panel",
    },
}


def _siding_strip(name, w, h):
    """One 6000 x 220 x h strip, 6000 mm full-width, 220 mm thick, h mm tall, with a 6 mm chamfered edge."""
    strip = s3d.material(
        s3d.chamfer(s3d.box(name, w, 204, h), 6, "side"), *SAGE
    )
    return s3d.at(strip, y=8, z=0)  # center 220 mm at y=0


def _verge_trim(name, w, h):
    """One 6000 x 16 x h verge trim board, 6000 mm full-width, 16 mm thick, h mm tall."""
    board = s3d.material(s3d.box(name, w, 16, h), *BIRCH)
    return s3d.at(board, y=-102, z=0)  # center 16 mm at y=-80


def _attic_frame():
    """Octagonal 540 mm louvered attic vent framed in birch: octagonal vent opening 540 x 540 mm (d = 540 mm) framed by two 120 mm wide side rails and two 120 mm wide end rails, all 16 mm thick."""
    vent = s3d.material(s3d.extrude("vent", s3d.polygon(8, 540), 16), *ALUM)
    vent = s3d.at(vent, z=944)
    rails = []
    for i in range(8):
        ang = math.radians(45 + 45 * i)
        dx, dz = 600 * math.cos(ang), 600 * math.sin(ang)
        rail = s3d.material(
            s3d.box(f"vent_rail_{i}", 16, 16, 800),
            *BIRCH,
        )
        rails.append(s3d.at(rail, x=dx / 2, y=-102, z=dz / 2 + 944))
        rails.append(s3d.at(s3d.copy(rail), x=-dx / 2, y=-102, z=-dz / 2 + 944))
    return s3d.group("attic_frame", vent, *rails)


def build():
    strips = [
        _siding_strip(f"siding_strip_{i:03d}", W, H if i % 2 == 0 else 1480)
        for i in range(10)
    ]
    ridge_trim = s3d.material(
        s3d.chamfer(s3d.box("ridge_trim", 16, 16, H), 6, "side"), *BIRCH
    )
    ridge_trim = s3d.at(ridge_trim, x=0, y=-102, z=0)
    verge_trim = _verge_trim("verge_trim", W, H)
    verge_trim = s3d.at(verge_trim, y=-102, z=0)
    attic_frame = _attic_frame()
    vent = s3d.material(
        s3d.chamfer(s3d.box("vent_panel_00", 540, 16, 800), 6, "side"), *ALUM
    )
    vent = s3d.at(vent, y=-102, z=944)
    return s3d.assembly(
        "c12_rambler_wall_full_gable_6x1500",
        *strips,
        ridge_trim,
        ridge_trim.s3d.transform(z=1480),
        verge_trim,
        verge_trim.s3d.transform(z=1480),
        attic_frame,
        vent,
    )
