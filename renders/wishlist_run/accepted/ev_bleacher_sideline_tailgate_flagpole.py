"""Telescoping sideline tailgate flagpole with tire-anchor baseplate and pennant."""
import sand3d as s3d

STEEL = ("steel", "#282C32")
ALUM = ("aluminium", "#C4CCD4")
FABRIC = ("fabric", "#D83228")


def build():
    parts = []
    # Tire-anchor steel baseplate seated at z=0
    base = s3d.chamfer(s3d.box("tire_anchor_baseplate", 680, 680, 48), 12)
    parts.append(s3d.material(s3d.at(base, z=0), *STEEL))

    # Telescoping aluminium mast (2 sections)
    with s3d.facets(12):
        mast_lo = s3d.at(s3d.cylinder("mast_lower_section", 64, 1650), z=48)
        mast_hi = s3d.at(s3d.cylinder("mast_upper_section", 44, 1252), z=1698)
        parts.append(s3d.material(mast_lo, *ALUM))
        parts.append(s3d.material(mast_hi, *ALUM))

    # Triangular fabric pennant flag at top
    flag_pts = [(22, 2820), (22, 2950), (420, 2885)]
    flag = s3d.at(s3d.extrude("pennant_flag", s3d.poly(flag_pts), 14), rx=90)
    parts.append(s3d.material(flag, *FABRIC))

    return s3d.assembly("ev_bleacher_sideline_tailgate_flagpole", *parts)
