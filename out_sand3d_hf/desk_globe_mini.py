"""Classic desktop terrestrial globe on walnut pedestal with brass meridian and spinning sphere."""
import sand3d as s3d

WALNUT = ("walnut", "#633F24")
BRASS = ("brass", "#D6A84C")
OCEAN = ("plastic", "#3A78A8")
LAND = ("leaf", "#6F9954")

W, D, H = 210, 210, 310


def build():
    parts = []
    # Turned circular walnut pedestal base at z=0..64 (d=210)
    with s3d.facets(10):
        base_disc = s3d.at(s3d.material(s3d.cylinder("walnut_pedestal_base", 210, 22), *WALNUT), z=0, rz=9)
        stem = s3d.at(s3d.material(s3d.cylinder("walnut_pedestal_stem", 42, 46), *WALNUT), z=20)
        parts.extend([base_disc, stem])

    # Curved brass C-shaped meridian cradle arc tilted 23 deg (reaching z=310)
    arm_b = s3d.at(s3d.material(s3d.box("meridian_arc_lower", 112, 16, 16), *BRASS), x=48, y=0, z=60, ry=-24)
    arm_m = s3d.at(s3d.material(s3d.box("meridian_arc_spine", 16, 12, 178), *BRASS), x=97, y=0, z=98)
    arm_t = s3d.at(s3d.material(s3d.box("meridian_arc_upper", 112, 16, 16), *BRASS), x=48, y=0, z=272, ry=24)
    parts.extend([arm_b, arm_m, arm_t])

    # Faceted ocean-blue globe sphere + raised olive leaf continent patches spinning on `globe_spin`
    with s3d.facets(10):
        sphere = s3d.at(s3d.material(s3d.sphere("ocean_globe_sphere", 176), *OCEAN), x=0, y=0, z=104)
    p1 = s3d.at(s3d.material(s3d.box("continent_americas", 42, 24, 72), *LAND), x=-20, y=-78, z=158)
    p2 = s3d.at(s3d.material(s3d.box("continent_eurasia", 64, 24, 54), *LAND), x=28, y=76, z=174)
    p3 = s3d.at(s3d.material(s3d.box("continent_africa", 44, 24, 56), *LAND), x=42, y=-72, z=152)
    globe_grp = s3d.group("spinning_globe_group", sphere, p1, p2, p3)

    parts.append(s3d.joint("globe_spin", globe_grp, on=s3d.bbox(arm_b, "+Z"), kind="revolute", axis="Z", range=(0, 360)))

    return s3d.assembly("desk_globe_mini", *parts)
