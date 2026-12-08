"""55-gallon drum hydraulic compactor press seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#383C40")
AMBER = ("painted_metal", "#C68A28")
DARK = ("painted_metal", "#24282C")


def build():
    parts = []
    # Wide steel baseplate with circular drum-centering ring
    baseplate = s3d.at(s3d.material(s3d.box("baseplate", 960, 880, 48), *STEEL), z=0)
    with s3d.facets(14):
        ring = s3d.at(s3d.material(s3d.tube("drum_centering_ring", 620, 520, 120), *DARK), z=48)
    parts.extend([baseplate, ring])

    # Twin tall H-beam uprights
    for side, sx in [("left", -400), ("right", 400)]:
        upright = s3d.at(s3d.material(s3d.box(f"upright_{side}", 120, 160, 1902), *AMBER), x=sx, z=48)
        parts.append(upright)

    # Overhead crushing platen ram + hydraulic cylinder
    crossbeam = s3d.at(s3d.material(s3d.box("overhead_crossbeam", 920, 180, 120), *AMBER), z=1830)
    platen = s3d.at(s3d.material(s3d.box("crushing_platen", 680, 680, 80), *DARK), z=1240)
    with s3d.facets(14):
        ram = s3d.at(s3d.material(s3d.cylinder("hydraulic_ram", 140, 510), *STEEL), z=1320)
    parts.extend([crossbeam, platen, ram])

    return s3d.assembly("recycler_drum_compactor_rig", *parts)
