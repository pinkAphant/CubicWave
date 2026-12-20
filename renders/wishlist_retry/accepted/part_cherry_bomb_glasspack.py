"""160x760x160 mm red glasspack resonator exhaust tube seated at z=0."""
import sand3d as s3d

RED = ("painted_metal", "#C82824")
STEEL = ("steel", "#9AA2AA")


def build():
    with s3d.facets(12):
        muffler = s3d.at(s3d.material(s3d.cylinder("glasspack_body", 160, 520), *RED), ry=90, x=-260, z=80)
        inlet = s3d.at(s3d.material(s3d.cylinder("inlet_stub", 56, 120), *STEEL), ry=90, x=260, z=80)
        outlet = s3d.at(s3d.material(s3d.cylinder("outlet_stub", 48, 120), *STEEL), ry=90, x=-380, z=80)
    return s3d.assembly("part_cherry_bomb_glasspack", muffler, inlet, outlet)
