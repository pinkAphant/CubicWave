"""Rust C12 copper skin windmill tower seated at z=0: oxidized copper (#3a8e7e) and hammered bronze (#b87333) lattice wind turbine tower with generator nacelle and three-blade rotor hub. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

COPPER = ("copper", "#b87333")
OXIDE = ("copper", "#3a8e7e")
STEEL = ("steel", "#3f444a")

BASE = 1400
TOP = 420
TOWER_H = 1960
NACELLE_Z = 2040


def build():
    parts = []
    with s3d.facets(8):
        # 4 corner lattice legs + 3 horizontal brace rings
        for i, (sx, sy) in enumerate(((1, 1), (1, -1), (-1, 1), (-1, -1))):
            parts.append(s3d.material(s3d.at(
                s3d.box(f"tower_leg_{i}", 90, 90, TOWER_H),
                x=sx * TOP / 2, y=sy * TOP / 2, z=0), *COPPER))
        for i, bz in enumerate((300, 900, 1500)):
            parts.append(s3d.material(s3d.at(
                s3d.box(f"brace_x_{i}", TOP + 90, 60, 60), z=bz), *OXIDE))
            parts.append(s3d.material(s3d.at(
                s3d.box(f"brace_y_{i}", 60, TOP + 90, 60), z=bz), *OXIDE))
        # generator nacelle + tail boom + tail fin
        parts.append(s3d.material(s3d.at(
            s3d.box("nacelle", 340, 620, 340), z=NACELLE_Z), *OXIDE))
        parts.append(s3d.material(s3d.at(
            s3d.box("tail_boom", 80, 560, 80), y=560, z=NACELLE_Z + 130), *COPPER))
        parts.append(s3d.material(s3d.at(
            s3d.box("tail_fin", 40, 300, 420), y=800, z=NACELLE_Z + 60), *OXIDE))
        # rotor hub + 3 blades (blades in the X/Z plane, hub axis along Y)
        parts.append(s3d.material(s3d.at(
            s3d.cylinder("rotor_hub", 220, 160), ry=90,
            x=-80, z=NACELLE_Z + 170), *COPPER))
        for i, ang in enumerate((0, 120, 240)):
            parts.append(s3d.material(s3d.at(
                s3d.box(f"blade_{i}", 90, 30, 620),
                x=0, z=NACELLE_Z + 170, ry=ang), *OXIDE))
    return s3d.assembly("c12_copper_windmill_tower", *parts)
