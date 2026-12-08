"""Folding pocket box-cutter utility knife with articulated blade."""
import sand3d as s3d

ORANGE = ("painted_metal", "#D95B26")
CHROME = ("chrome", "#DCE2E8")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    # Lower handle shell (z=0..9)
    lower = s3d.at(s3d.material(s3d.box("handle_lower", 112, 34, 9), *ORANGE), z=0)
    parts.append(lower)

    # Upper handle shell (z=9..18)
    upper = s3d.at(s3d.material(s3d.box("handle_upper", 112, 34, 9), *ORANGE), z=9)
    parts.append(upper)

    # Belt clip on top (z=18..22)
    clip = s3d.at(s3d.material(s3d.box("belt_clip", 48, 14, 4), *STEEL), x=28, z=18)
    parts.append(clip)

    # Lock button on side
    lock = s3d.at(s3d.material(s3d.box("lock_button", 16, 6, 10), *STEEL), x=32, y=-17, z=4)
    parts.append(lock)

    # Half-open trapezoid chrome blade on revolute hinge
    blade_profile = s3d.poly([(-36, 0), (36, 0), (24, 18), (-24, 18)])
    blade = s3d.at(
        s3d.material(s3d.extrude("knife_blade", blade_profile, 4), *CHROME),
        x=-24,
        y=2,
        z=9,
        rx=90,
    )
    blade_grp = s3d.group("knife_blade_hinge_grp", blade)
    parts.append(s3d.joint("knife_blade_hinge", blade_grp, on=s3d.bbox(upper, "-X+Y+Z"), kind="revolute", axis="Z", range=(0, 90)))

    return s3d.assembly("utility_knife_folding", *parts)
