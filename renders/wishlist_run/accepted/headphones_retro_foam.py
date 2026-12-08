"""1980s lightweight Walkman-style headphones with bright orange foam ear-pads."""
import sand3d as s3d

STEEL = ("brushed_steel", "#B8C0C8")
FOAM = ("foam", "#F07824")
DARK = ("plastic", "#22252A")


def build():
    parts = []
    # Thin brushed-steel headband arch seated at z=0
    with s3d.facets(12):
        arch_outer = s3d.at(s3d.cylinder("headband_arch_outer", 146, 16), x=0, y=8, z=73, rx=90)
        arch_cut = s3d.at(s3d.cylinder("headband_arch_cut", 122, 24), x=0, y=12, z=73, rx=90)
        arch = s3d.cut(arch_outer, arch_cut)
        parts.append(s3d.material(arch, *STEEL))

    # Left & right earcups + bright orange foam ear-pads
    for side, sx in [("left", -62), ("right", 62)]:
        with s3d.facets(12):
            cup = s3d.at(s3d.cylinder(f"earcup_{side}", 52, 22), x=sx, y=11, z=26, rx=90)
            pad = s3d.at(s3d.cylinder(f"foam_pad_{side}", 48, 14), x=sx, y=-4, z=28, rx=90)
            parts.append(s3d.material(cup, *DARK))
            parts.append(s3d.material(pad, *FOAM))

    return s3d.assembly("headphones_retro_foam", *parts)
