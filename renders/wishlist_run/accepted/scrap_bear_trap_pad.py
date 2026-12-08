"""Heavy rusted steel spring-jaw bear trap seated at z=0 (420x440x145 mm)."""
import sand3d as s3d

RUST = ("steel", "#6d4128")
JAW = ("steel", "#45494e")


def build():
    parts = []
    # Arched base frame rails
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"base_rail_{sx}", 24, 440, 24), *RUST), x=sx * 198, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_cross", 420, 24, 24), *RUST), z=0))
    # Twin opposing serrated toothed jaws held open
    for sy in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"jaw_bar_{sy}", 420, 20, 20), *JAW), y=sy * 150, z=100))
        for tx in range(-180, 181, 60):
            parts.append(s3d.at(s3d.material(s3d.wedge(f"tooth_{sy}_{tx}", 24, 24, 45), *JAW), x=tx, y=sy * 150, z=120))
    # Central circular pressure pan
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pressure_pan", 150, 20), *RUST), z=24))
    # Heavy U-leaf springs
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"spring_{sx}", 20, 120, 100), *JAW), x=sx * 120, z=24))
    return s3d.assembly("scrap_bear_trap_pad", *parts)
