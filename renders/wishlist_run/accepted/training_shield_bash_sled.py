"""Heavy Shield-Bash Training Sled 760x1120x1340 mm seated at z=0: steel ski runners loaded with rock ballast blocks and a tilted leather impact pad (s3d.facets(8))."""
import sand3d as s3d

STEEL = ("steel", "#3A4048")
ROCK = ("rock", "#787C82")
LEATHER = ("leather", "#5A3824")


def build():
    parts = []
    for sx in (-320, 320):
        parts.append(s3d.at(s3d.material(s3d.box(f"ski_runner_{sx}", 60, 1120, 60), *STEEL), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("sled_deck", 760, 1000, 60), *STEEL), z=60))
    with s3d.facets(8):
        for i, (bx, by) in enumerate(((-180, -260), (180, -260), (-180, 60), (180, 60), (0, -120))):
            parts.append(s3d.at(s3d.material(s3d.box(f"ballast_{i}", 260, 260, 260), *ROCK), x=bx, y=by, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("impact_pad", 700, 90, 1100), *LEATHER), y=-420, z=120, rx=-12))
    return s3d.assembly("training_shield_bash_sled", *parts)
