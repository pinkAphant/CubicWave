"""smash_box_cardboard_open_flaps: open-top smashable empty corrugated cardboard carton with splayed flaps at z=0 (620x520x480mm).

Hollow 460x360x340 tan cardboard box shell (14mm walls, open top cavity) with four top flaps (14mm thick) folded outward at varied 110-to-135 degree angles so players see cleanly inside.
"""
import sand3d as s3d

KRAFT = ("birch", "#C9A26B")
KRAFT_FLAP = ("pine", "#B9905E")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "smash_box_cardboard_open_flaps",
    "mass_kg": {"smash_box_cardboard_open_flaps": 2.0},
    "root_extras": {"propRole": "smashable_box", "socketType": "prop", "contactDots": []},
}


def build():
    shell = s3d.box("carton_shell", 460, 360, 340)
    s3d.at(shell, z=0)
    cavity = s3d.box("cavity_cutter", 432, 332, 340)
    s3d.at(cavity, z=14)
    shell = s3d.material(s3d.cut(shell, cavity), *KRAFT)

    flap_px = s3d.material(s3d.box("flap_px", 14, 332, 161), *KRAFT_FLAP)
    s3d.at(flap_px, x=223.44, y=0, z=337, ry=30)
    flap_nx = s3d.material(s3d.box("flap_nx", 14, 332, 140), *KRAFT_FLAP)
    s3d.at(flap_nx, x=-214.6, y=0, z=336, ry=-40)
    flap_py = s3d.material(s3d.box("flap_py", 300, 14, 161), *KRAFT_FLAP)
    s3d.at(flap_py, x=0, y=173.44, z=337, rx=-30)
    flap_ny = s3d.material(s3d.box("flap_ny", 300, 14, 140), *KRAFT_FLAP)
    s3d.at(flap_ny, x=0, y=-164.6, z=336, rx=40)

    return s3d.assembly(
        "smash_box_cardboard_open_flaps", shell, flap_px, flap_nx, flap_py, flap_ny)
