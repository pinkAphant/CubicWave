"""1980s lightweight Walkman-style headphones with bright orange foam ear-pads."""
import sand3d as s3d

STEEL = ("brushed_steel", "#B8C0C8")
FOAM = ("foam", "#F07824")
DARK = ("plastic", "#22252A")


def build():
    parts = []
    # Thin brushed-steel headband arch seated at z=0 (width 146 mm)
    with s3d.facets(12):
        arch_outer = s3d.extrude("headband_arch", s3d.polygon(12, 146), 14)
        arch_cut = s3d.at(s3d.extrude("headband_cut", s3d.polygon(12, 122), 20), z=-2)
        headband = s3d.cut(arch_outer, arch_cut)
        parts.append(s3d.at(s3d.material(headband, *STEEL), z=0, rx=90))

        # Round bright orange foam ear-pads (d=52 mm, h=22 mm)
        for side, sx in (("left", -1), ("right", 1)):
            pad = s3d.at(s3d.material(s3d.cylinder(f"foam_pad_{side}", 52, 22), *FOAM), x=sx * 53, y=11, z=26, rx=90)
            parts.append(pad)
            # Short dark connector stems linking headband arms to ear-pads
            stem = s3d.at(s3d.material(s3d.box(f"pad_stem_{side}", 10, 14, 34), *DARK), x=sx * 62, y=0, z=22)
            parts.append(stem)

    return s3d.assembly("headphones_retro_foam", *parts)
