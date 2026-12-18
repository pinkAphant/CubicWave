"""55-gallon drum hydraulic compactor press with H-beam uprights and overhead ram."""
import sand3d as s3d

STEEL = ("steel", "#383C40")
OCHRE = ("painted_metal", "#C68A28")
DARK = ("steel", "#222528")

W, D, H = 960, 880, 1950


def build():
    parts = []
    # Wide baseplate seated at z=0
    base = s3d.at(s3d.material(s3d.box("baseplate", 960, 880, 48), *STEEL), z=0)
    parts.append(base)

    # Circular drum-centering ring on baseplate
    with s3d.facets(14):
        ring = s3d.at(s3d.material(s3d.tube("drum_centering_ring", 620, 540, 120), *DARK), z=48)
        parts.append(ring)

    # Twin tall H-beam uprights
    for side, sx in [("left", -380), ("right", 380)]:
        web = s3d.at(s3d.material(s3d.box(f"h_beam_web_{side}", 48, 220, 1660), *OCHRE), x=sx, z=48)
        flange_f = s3d.at(s3d.material(s3d.box(f"h_beam_flange_f_{side}", 120, 32, 1660), *OCHRE), x=sx, y=-110, z=48)
        flange_b = s3d.at(s3d.material(s3d.box(f"h_beam_flange_b_{side}", 120, 32, 1660), *OCHRE), x=sx, y=110, z=48)
        parts.extend([web, flange_f, flange_b])

    # Overhead crossbeam + crushing platen ram
    crossbeam = s3d.at(s3d.material(s3d.box("overhead_crossbeam", 880, 260, 120), *OCHRE), z=1708)
    ram_head = s3d.at(s3d.material(s3d.box("crushing_platen_ram", 680, 680, 140), *DARK), z=1480)
    ram_piston = s3d.at(s3d.material(s3d.box("ram_piston_shaft", 180, 180, 120), *STEEL), z=1620)
    parts.extend([crossbeam, ram_head, ram_piston])

    return s3d.assembly("recycler_drum_compactor_rig", *parts)
