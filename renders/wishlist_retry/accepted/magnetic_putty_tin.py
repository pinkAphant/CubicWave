import sand3d as s3d

STEEL = ("brushed_steel", "#B6BEC6")
SLIME = ("steel", "#2A2D34")
NEODYMIUM = ("chrome", "#D8DEE5")


def build():
    with s3d.facets(24):
        tin = s3d.at(s3d.material(s3d.cylinder("open_putty_tin", 84, 30), *STEEL), z=0)
        cavity = s3d.at(s3d.cylinder("putty_cavity_tool", 72, 24), z=8)
        tin = s3d.cut(tin, cavity)
    parts = [tin]
    with s3d.facets(4):
        for i, (x, y, h) in enumerate(((-18, -12, 18), (0, 8, 22), (18, -10, 16))):
            parts.append(s3d.at(s3d.material(s3d.cone(f"magnetic_slime_spike_{i}", 18, h, d2=0), *SLIME), x=x, y=y, z=8))
    parts.append(s3d.at(s3d.material(s3d.box("neodymium_cube", 18, 18, 18), *NEODYMIUM), x=12, y=12, z=8))
    return s3d.assembly("magnetic_putty_tin", *parts)
